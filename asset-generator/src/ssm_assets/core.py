from __future__ import annotations

import json
import logging
import os
import re
import sqlite3
import threading
import time
from pathlib import Path
from typing import Any

import httpx
import yaml
from dotenv import load_dotenv
from PIL import Image, ImageOps

ROOT = Path(os.environ.get("ASSET_ROOT", Path(__file__).resolve().parents[2])).resolve()
load_dotenv(ROOT / ".env")
STATUSES = ("pending", "generating_prompt", "generating_image", "processing", "review", "completed", "failed")
ID_RE = re.compile(r"^T\d{2,}$")
class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        value = {"time": self.formatTime(record), "level": record.levelname, "message": record.getMessage()}
        if record.exc_info:
            value["exception"] = self.formatException(record.exc_info)
        return json.dumps(value, ensure_ascii=False)


_handler = logging.StreamHandler()
_handler.setFormatter(JsonFormatter())
logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"), handlers=[_handler], force=True)
log = logging.getLogger("ssm_assets")
STOP_REQUESTED = threading.Event()


def settings() -> dict[str, Any]:
    data = yaml.safe_load((ROOT / "config/settings.yaml").read_text())
    for key, env in (("ollama_url", "OLLAMA_URL"), ("ollama_model", "OLLAMA_MODEL"), ("comfyui_url", "COMFYUI_URL"), ("api_url", "API_URL")):
        if os.getenv(env):
            data[key] = os.environ[env]
    return data


def check_generation_services() -> None:
    """Fail before changing the queue if local inference services are unavailable."""
    cfg = settings()
    for service, url in (
        ("Ollama", f"{cfg['ollama_url']}/api/tags"),
        ("ComfyUI", f"{cfg['comfyui_url']}/system_stats"),
    ):
        try:
            response = httpx.get(url, timeout=3)
            response.raise_for_status()
        except httpx.HTTPError as exc:
            raise RuntimeError(
                f"{service} is unavailable at {url}. Start the local services with `make start`, "
                "then retry; no generation task was queued."
            ) from exc


def catalog() -> tuple[list[dict[str, Any]], list[str]]:
    obj = json.loads((ROOT / settings()["catalog"]).read_text())
    if not isinstance(obj.get("nodes"), list) or not isinstance(obj.get("categories"), list):
        raise ValueError("Catalog must contain nodes and categories arrays")
    ids: set[str] = set()
    for item in obj["nodes"]:
        if not ID_RE.fullmatch(str(item.get("id", ""))):
            raise ValueError(f"Invalid technology id: {item.get('id')}")
        if item["id"] in ids:
            raise ValueError(f"Duplicate technology id: {item['id']}")
        ids.add(item["id"])
        for field in ("name", "category", "description"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise ValueError(f"{item['id']} missing {field}")
    if set(obj["categories"]) != {x["category"] for x in obj["nodes"]}:
        raise ValueError("Categories do not match technology categories")
    return obj["nodes"], obj["categories"]


def db() -> sqlite3.Connection:
    path = ROOT / settings()["database"]
    path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path, timeout=30)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("""CREATE TABLE IF NOT EXISTS tasks (
      id TEXT PRIMARY KEY, category TEXT NOT NULL, kind TEXT NOT NULL DEFAULT 'technology',
      status TEXT NOT NULL, attempts INTEGER NOT NULL DEFAULT 0, prompt TEXT,
      error TEXT, elapsed_seconds REAL, peak_memory_mb REAL, updated_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
    con.commit()
    return con


def output_path(asset_id: str, kind: str = "technology") -> Path:
    if kind == "category":
        return ROOT / "assets/originals/categories" / f"{asset_id}.png"
    return ROOT / "assets/originals/technologies" / f"{asset_id}.png"


def candidate_path(asset_id: str) -> Path:
    return ROOT / "assets/review" / f"{asset_id}.png"


def _is_image(path: Path, size: int | None = None) -> bool:
    try:
        with Image.open(path) as image:
            image.verify()
        with Image.open(path) as image:
            return image.format == "PNG" and (size is None or image.size == (size, size))
    except (OSError, ValueError):
        return False


def enqueue(ids: list[str] | None = None, force: bool = False) -> int:
    nodes, categories = catalog()
    category_cfg = yaml.safe_load((ROOT / "config/categories.yaml").read_text())
    all_entries = [(n["id"], n["category"], "technology") for n in nodes]
    all_entries += [(category_cfg[c]["slug"], c, "category") for c in categories]
    valid_ids = {x[0] for x in all_entries}
    if ids and not set(ids) <= valid_ids:
        raise ValueError(f"Unknown asset id(s): {', '.join(sorted(set(ids) - valid_ids))}")
    entries = all_entries if ids is None else [entry for entry in all_entries if entry[0] in ids]
    con = db()
    count = 0
    for aid, cat, kind in entries:
        if not force:
            prefix = "categories" if kind == "category" else "technologies"
            published = [ROOT / f"assets/{size}x{size}/{prefix}/{aid}.png" for size in (64, 32)]
            candidate_original = candidate_path(aid)
            candidate_sizes = [ROOT / f"assets/review/{size}x{size}/{prefix}/{aid}.png" for size in (64, 32)]
            is_published = all(_is_image(path, size) for path, size in zip(published, (64, 32)))
            is_candidate = _is_image(candidate_original, int(settings().get("image_size", 512))) and all(_is_image(path, size) for path, size in zip(candidate_sizes, (64, 32)))
            if is_published or is_candidate:
                current = con.execute("SELECT status FROM tasks WHERE id=?", (aid,)).fetchone()
                inferred_status = "completed" if is_published else "review"
                if current is None:
                    con.execute("INSERT INTO tasks(id,category,kind,status,attempts) VALUES(?,?,?,?,0)", (aid, cat, kind, inferred_status))
                elif is_published and current["status"] in {"pending", "failed"}:
                    con.execute("UPDATE tasks SET status='completed',error=NULL,updated_at=CURRENT_TIMESTAMP WHERE id=?", (aid,))
                continue
            if any(path.exists() and not _is_image(path) for path in [*published, candidate_original, *candidate_sizes]):
                log.warning("Corrupt image will be regenerated: %s", aid)
        con.execute("""INSERT INTO tasks(id,category,kind,status,attempts,error) VALUES(?,?,?,'pending',0,NULL)
          ON CONFLICT(id) DO UPDATE SET category=excluded.category,kind=excluded.kind,status='pending',attempts=0,error=NULL,updated_at=CURRENT_TIMESTAMP""", (aid, cat, kind))
        count += 1
    con.commit()
    return count


def _reference_b64() -> str | None:
    import base64
    p = ROOT / settings()["reference"]
    return base64.b64encode(p.read_bytes()).decode() if p.exists() else None


def make_prompt(asset: dict[str, Any], category: str, kind: str = "technology") -> str:
    cfg = yaml.safe_load((ROOT / "config/categories.yaml").read_text())
    color = cfg[category]["color"]
    reference = _reference_b64()
    ref_note = "Use the supplied image for its professional rendering quality, metal materials, lighting, and contrast only. Do not copy its subject, composition, or border." if reference else ""
    subject = asset.get("name", category) if kind == "technology" else f"a symbolic category emblem for {category}"
    description = asset.get("description", f"Category emblem representing {category}")
    prerequisites = asset.get("prerequisites", "")
    messages = [
        {"role": "system", "content": "Return only a JSON object with one string field named prompt. Write the image prompt in English. No markdown."},
        {"role": "user", "content": f"Create one square professional AAA sci-fi real-time strategy game technology icon illustration. Subject: {subject}. Technical meaning: {description}. Prerequisites context: {prerequisites}. Preserve natural white, dark steel and industrial material colors; use category accent color {color} only for restrained luminous details, never as a monochrome image filter. Semi-realistic detailed 3D game artwork, realistic metal surfaces with depth, cinematic high-contrast lighting, a single unmistakable centered subject filling about 75 percent of the frame, detailed space or lunar background kept secondary, clearly readable at 32 pixels. Keep a clean outer edge. {ref_note} No abstraction, excessive holograms, digital noise, text, letters, numbers, logos, watermark, collage, no frame or border."},
    ]
    payload: dict[str, Any] = {"model": settings()["ollama_model"], "messages": messages, "stream": False, "format": {"type": "object", "properties": {"prompt": {"type": "string"}}, "required": ["prompt"]}, "keep_alive": "5m"}
    if reference:
        messages[1]["images"] = [reference]
    with httpx.Client(timeout=settings().get("ollama_timeout", 300)) as client:
        response = client.post(f"{settings()['ollama_url']}/api/chat", json=payload)
        response.raise_for_status()
        prompt = json.loads(response.json()["message"]["content"])["prompt"]
        if not isinstance(prompt, str) or len(prompt) < 30:
            raise ValueError("Ollama returned an invalid prompt")
        # Release Ollama weights before asking ComfyUI for memory.
        client.post(f"{settings()['ollama_url']}/api/generate", json={"model": settings()["ollama_model"], "keep_alive": 0}, timeout=15).raise_for_status()
        return prompt


def frame_image(image: Image.Image) -> Image.Image:
    """Composite an extracted transparent frame when one has been prepared."""
    frame_path = ROOT / settings()["frame"]
    image = image.convert("RGBA")
    if frame_path.exists():
        with Image.open(frame_path) as frame:
            frame = ImageOps.fit(frame.convert("RGBA"), image.size, method=Image.Resampling.LANCZOS)
            image.alpha_composite(frame)
    return image


def save_outputs(source: Path, aid: str, category: str, kind: str = "technology") -> None:
    with Image.open(source) as im:
        im.verify()
    with Image.open(source) as im:
        if im.width != im.height:
            raise ValueError(f"Generated source must be square, got {im.size}")
        if im.width < 512 or im.height < 512:
            raise ValueError(f"Generated source is too small: {im.size}")
        original = frame_image(im)
    original_path = ROOT / "assets/review" / f"{aid}.png"
    original_path.parent.mkdir(parents=True, exist_ok=True)
    original_path.unlink(missing_ok=True)
    original.save(original_path, format="PNG", optimize=True)
    prefix = "categories" if kind == "category" else "technologies"
    for size in (64, 32):
        dest = ROOT / f"assets/review/{size}x{size}/{prefix}" / f"{aid}.png"
        dest.parent.mkdir(parents=True, exist_ok=True)
        original.resize((size, size), Image.Resampling.LANCZOS).save(dest, format="PNG", optimize=True)


def wait_for_image(prompt: str, seed: int) -> Path:
    """Submit one ComfyUI task and poll its history before returning the output."""
    cfg = settings()
    workflow = json.loads((ROOT / cfg["workflow"]).read_text())
    # Workflow template is parameterized and follows the ComfyUI API prompt graph format.
    workflow["4"]["inputs"]["text"] = prompt
    workflow["7"]["inputs"]["noise_seed"] = seed
    workflow["13"]["inputs"]["filename_prefix"] = "ssm"
    size = int(cfg.get("image_size", 1024))
    workflow["6"]["inputs"].update(width=size, height=size)
    workflow["10"]["inputs"].update(width=size, height=size)
    with httpx.Client(timeout=cfg["request_timeout"]) as client:
        reference = ROOT / cfg["reference"]
        if reference.exists():
            upload = client.post(f"{cfg['comfyui_url']}/upload/image", files={"image": (reference.name, reference.read_bytes(), "image/png")}, data={"type": "input", "overwrite": "true"})
            upload.raise_for_status()
            workflow["14"]["inputs"]["image"] = upload.json()["name"]
        else:
            for node_id in ("14", "15", "16"):
                workflow.pop(node_id, None)
            workflow["8"]["inputs"]["positive"] = ["4", 0]
        submitted = client.post(f"{cfg['comfyui_url']}/prompt", json={"prompt": workflow})
        if submitted.is_error:
            raise RuntimeError(f"ComfyUI /prompt failed: {submitted.status_code} {submitted.text}")
        prompt_id = submitted.json()["prompt_id"]
        deadline = time.monotonic() + cfg["request_timeout"] * 10
        import psutil
        comfy_processes = [p for p in psutil.process_iter(["name", "cmdline"]) if "main.py" in " ".join(p.info.get("cmdline") or []) and "comfyui" in " ".join(p.info.get("cmdline") or []).lower()]
        peak_memory = 0.0
        while time.monotonic() < deadline:
            for proc in comfy_processes:
                try:
                    peak_memory = max(peak_memory, proc.memory_info().rss / 1024**2)
                except (psutil.Error, OSError):
                    pass
            time.sleep(cfg["poll_interval"])
            r = client.get(f"{cfg['comfyui_url']}/history/{prompt_id}")
            r.raise_for_status()
            item = r.json().get(prompt_id, {})
            history_status = item.get("status", {})
            if history_status.get("status_str") == "error":
                raise RuntimeError(f"ComfyUI execution failed: {json.dumps(history_status, ensure_ascii=False)}")
            for output in item.get("outputs", {}).values():
                for image in output.get("images", []):
                    data = client.get(f"{cfg['comfyui_url']}/view", params=image)
                    data.raise_for_status()
                    target = ROOT / "data" / f"{prompt_id}.png"
                    target.write_bytes(data.content)
                    # Attach peak RSS metric to the downloaded file for persistence by caller.
                    (ROOT / "data" / f"{prompt_id}.memory").write_text(str(round(peak_memory, 1)))
                    return target
        raise TimeoutError(f"ComfyUI task timed out: {prompt_id}")


def process_task(row: sqlite3.Row, assets: dict[str, dict[str, Any]]) -> None:
    con = db()
    aid, kind = row["id"], row["kind"]
    prompt = row["prompt"]
    for attempt in range(row["attempts"], settings()["max_attempts"]):
        started = time.monotonic()
        try:
            con.execute("UPDATE tasks SET status='generating_prompt',attempts=?,updated_at=CURRENT_TIMESTAMP WHERE id=?", (attempt + 1, aid)); con.commit()
            asset = assets.get(aid, {"name": row["category"], "description": f"Category icon for {row['category']}"})
            if not prompt:
                prompt = make_prompt(asset, row["category"], kind)
            (ROOT / "prompts").mkdir(exist_ok=True)
            (ROOT / "prompts" / f"{aid}.txt").write_text(prompt)
            con.execute("UPDATE tasks SET prompt=?,status='generating_image',updated_at=CURRENT_TIMESTAMP WHERE id=?", (prompt, aid)); con.commit()
            source = wait_for_image(prompt, int(time.time_ns() % (2**32)))
            memory_path = source.with_suffix(".memory")
            peak_memory = float(memory_path.read_text()) if memory_path.exists() else None
            con.execute("UPDATE tasks SET status='processing',updated_at=CURRENT_TIMESTAMP WHERE id=?", (aid,)); con.commit()
            save_outputs(source, aid, row["category"], kind)
            elapsed = time.monotonic() - started
            con.execute("UPDATE tasks SET status='review',elapsed_seconds=?,peak_memory_mb=?,updated_at=CURRENT_TIMESTAMP WHERE id=?", (elapsed, peak_memory, aid)); con.commit()
            return
        except Exception as exc:
            error = str(exc)
            if isinstance(exc, httpx.HTTPStatusError):
                error = f"{exc} {exc.response.text}"
            if any(term in error.lower() for term in ("out of memory", "mps backend", "memory pressure")):
                log.error("memory pressure detected for task %s: %s", aid, error, exc_info=True)
                error = f"memory pressure: {error}"
            else:
                log.exception("task %s attempt %s failed", aid, attempt + 1)
            if attempt + 1 < settings()["max_attempts"]:
                time.sleep(settings()["backoff_seconds"] * (2**attempt))
            else:
                con.execute("UPDATE tasks SET status='failed',error=?,updated_at=CURRENT_TIMESTAMP WHERE id=?", (error, aid)); con.commit()


def run(ids: list[str] | None = None, resume: bool = False) -> dict[str, int]:
    nodes, _ = catalog()
    check_generation_services()
    if not resume:
        enqueue(ids)
    con = db()
    if resume:
        con.execute("UPDATE tasks SET status='pending' WHERE status IN ('generating_prompt','generating_image','processing')")
        con.commit()
    assets = {x["id"]: x for x in nodes}
    if ids:
        marks = ",".join("?" for _ in ids)
        rows = con.execute(f"SELECT * FROM tasks WHERE status IN ('pending','failed') AND id IN ({marks}) ORDER BY rowid", ids).fetchall()
    else:
        rows = con.execute("SELECT * FROM tasks WHERE status IN ('pending','failed') ORDER BY rowid").fetchall()
    for row in rows:
        if STOP_REQUESTED.is_set():
            break
        process_task(row, assets)
    return {r["status"]: r["n"] for r in con.execute("SELECT status,count(*) n FROM tasks GROUP BY status")}


def sync_asset_catalog() -> dict[str, Any]:
    """Rebuild the visual sidecar from the canonical tree and current files/tasks."""
    project = ROOT.parent
    source_path = ROOT / settings()["catalog"]
    source = json.loads(source_path.read_text())
    sidecar_path = project / "assets/asset-catalog.json"
    previous = json.loads(sidecar_path.read_text()) if sidecar_path.exists() else {}
    old_tech = {item["id"]: item for item in previous.get("technologies", []) if item.get("id")}
    old_cats = {item["name"]: item for item in previous.get("categories", []) if item.get("name")}
    cfg = yaml.safe_load((ROOT / "config/categories.yaml").read_text())
    con = db()
    task_rows = {row["id"]: dict(row) for row in con.execute("SELECT * FROM tasks")}
    style = (
        "Professional AAA sci-fi RTS game icon, semi-realistic detailed 3D industrial hardware, "
        "realistic metallic materials and depth, cinematic high-contrast lighting, natural white and "
        "dark steel colors with the category color only as restrained luminous accents, never a "
        "monochrome filter. One centered identifiable subject filling about 75 percent of the image; "
        "detailed space or lunar background kept secondary; crisp and readable at 32 px. No abstract "
        "hologram, digital noise, text, logo, watermark, no frame or border."
    )

    def valid(path: Path, size: int | None = None) -> bool:
        return _is_image(path, size)

    def rel(path: Path | None) -> str | None:
        return path.relative_to(project).as_posix() if path and path.exists() else None

    def task_status(asset_id: str, kind: str, category: str, files: dict[str, str | None]) -> str:
        row = task_rows.get(asset_id)
        if row and row["status"] in STATUSES and row["status"] not in {"pending", "completed"}:
            return row["status"]
        prefix = "categories" if kind == "category" else "technologies"
        candidate = candidate_path(asset_id)
        candidate_sizes = [ROOT / f"assets/review/{n}x{n}/{prefix}/{asset_id}.png" for n in (64, 32)]
        if valid(candidate, int(settings().get("image_size", 512))) and all(valid(path, n) for path, n in zip(candidate_sizes, (64, 32))):
            return "review"
        if files["64"] and files["32"]:
            return "completed"
        return row["status"] if row and row["status"] in STATUSES else "pending"

    category_meta: dict[str, dict[str, Any]] = {}
    for name in source["categories"]:
        settings_for_category = cfg[name]
        old = old_cats.get(name, {})
        slug = settings_for_category["slug"]
        target64 = ROOT / f"assets/64x64/categories/{slug}.png"
        target32 = ROOT / f"assets/32x32/categories/{slug}.png"
        original = output_path(slug, "category")
        files = {"original": rel(original) if valid(original, int(settings().get("image_size", 512))) else None, "64": rel(target64) if valid(target64, 64) else None, "32": rel(target32) if valid(target32, 32) else None}
        color_hex = settings_for_category["color"]
        color_name = old.get("color") or color_hex
        subject = old.get("visual_subject") or f"a symbolic emblem representing {name}"
        prompt = f"{subject}. {style} Category accent: {color_name} ({color_hex})."
        category_meta[name] = {"id": slug, "name": name, "color": color_name, "color_hex": color_hex, "visual_subject": subject, "prompt": prompt, "filename": f"{slug}.png", "status": task_status(slug, "category", name, files), "files": files}

    technologies: list[dict[str, Any]] = []
    for node in source["nodes"]:
        aid = node["id"]
        old = old_tech.get(aid, {})
        category = category_meta[node["category"]]
        visual_subject = old.get("visual_subject") or node["name"].split("—", 1)[-1].strip()
        color_name = old.get("color") or category["color"]
        prefix = "technologies"
        original = output_path(aid)
        target64 = ROOT / f"assets/64x64/{prefix}/{aid}.png"
        target32 = ROOT / f"assets/32x32/{prefix}/{aid}.png"
        legacy64 = project / "icons/technologies" / f"{aid}-64.png"
        legacy32 = project / "icons/technologies" / f"{aid}-32.png"
        file64 = target64 if valid(target64, 64) else legacy64 if valid(legacy64, 64) else None
        file32 = target32 if valid(target32, 32) else legacy32 if valid(legacy32, 32) else None
        files = {"original": rel(original) if valid(original, int(settings().get("image_size", 512))) else None, "64": rel(file64), "32": rel(file32)}
        prompt = f"{visual_subject}. {style} Category accent: {color_name} ({category['color_hex']})."
        item = {**node, "category_id": category["id"], "color": color_name, "color_hex": category["color_hex"], "visual_subject": visual_subject, "prompt": prompt, "filename": f"{aid}.png", "status": task_status(aid, "technology", node["category"], files), "files": files}
        if item["status"] == "completed" and old.get("status") == "validated":
            item["review_status"] = "validated"
        technologies.append(item)

    # Only use a dedicated art-direction image supplied for this project.
    reference_candidates = [project / "assets/reference.png", ROOT / "input/reference.png"]
    reference_path = next((path for path in reference_candidates if valid(path)), None)
    reference = rel(reference_path)
    if reference:
        settings_path = ROOT / "config/settings.yaml"
        settings_data = yaml.safe_load(settings_path.read_text())
        settings_data["reference"] = os.path.relpath(reference_path, ROOT)
        settings_path.write_text(yaml.safe_dump(settings_data, allow_unicode=True, sort_keys=False))

    result = {
        "schema_version": 1,
        "path_base": "project_root",
        "source_catalog": "docs/conception/exports/arbre-technologique.json",
        "style_prompt": style,
        "negative_prompt": "text, letters, numbers, watermark, logo, collage, multiple panels, clutter, blurry, frame, border",
        "reference_image": reference,
        "reference_instructions": "Use the dedicated reference only to evaluate art direction; compare with the no-reference output to detect subject contamination.",
        "generation": {"width": int(settings().get("image_size", 1024)), "height": int(settings().get("image_size", 1024)), "concurrency": 1, "export_sizes": [32, 64], "format": "PNG", "frame_mode": "awaiting-reference-extraction" if not (ROOT / settings()["frame"]).is_file() else "reference-extracted-transparent-overlay"},
        "categories": [category_meta[name] for name in source["categories"]],
        "technologies": technologies,
    }
    sidecar_path.parent.mkdir(parents=True, exist_ok=True)
    sidecar_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    mirror_path = project / "assets/arbre-technologique.json"
    canonical_bytes = source_path.read_bytes()
    if not mirror_path.exists() or mirror_path.read_bytes() != canonical_bytes:
        mirror_path.write_bytes(canonical_bytes)
    return result


def create_manifest() -> dict[str, Any]:
    nodes, _ = catalog()
    cfg = yaml.safe_load((ROOT / "config/categories.yaml").read_text())
    entries = []
    for n in nodes:
        entries.append({"id": n["id"], "name": n["name"], "category": n["category"], "original": str(output_path(n["id"])), "64": f"assets/64x64/technologies/{n['id']}.png", "32": f"assets/32x32/technologies/{n['id']}.png"})
    for c in cfg:
        slug = cfg[c]["slug"]
        entries.append({"id": slug, "name": c, "category": c, "kind": "category", "original": str(output_path(slug, "category")), "64": f"assets/64x64/categories/{slug}.png", "32": f"assets/32x32/categories/{slug}.png"})
    con = db()
    status_by_id = {r["id"]: r["status"] for r in con.execute("SELECT id,status FROM tasks")}
    for item in entries:
        item["status"] = status_by_id.get(item["id"], "pending")
        item["files"] = {key: value if (ROOT / value).exists() else None for key, value in (("64", item["64"]), ("32", item["32"]))}
        original = output_path(item["id"], "category" if item.get("kind") == "category" else "technology")
        item["original"] = str(original) if original.exists() else None
    result = {"count": len(entries), "assets": entries, "tasks": [dict(r) for r in con.execute("SELECT id,status,attempts,error,elapsed_seconds,peak_memory_mb FROM tasks ORDER BY rowid")]}
    (ROOT / "manifest.json").write_text(json.dumps(result, ensure_ascii=False, indent=2))
    sync_asset_catalog()
    return result


def gallery_html() -> Path:
    manifest = create_manifest()
    cards = []
    for item in manifest["assets"]:
        prefix = "categories" if item.get("kind") == "category" else "technologies"
        review64 = ROOT / f"assets/review/64x64/{prefix}/{item['id']}.png"
        review32 = ROOT / f"assets/review/32x32/{prefix}/{item['id']}.png"
        image64 = f"assets/review/64x64/{prefix}/{item['id']}.png" if review64.exists() else f"assets/64x64/{prefix}/{item['id']}.png"
        image32 = f"assets/review/32x32/{prefix}/{item['id']}.png" if review32.exists() else f"assets/32x32/{prefix}/{item['id']}.png"
        review_button = f"<button onclick=\"review('{item['id']}','completed')\">Valider</button>" if review64.exists() else ""
        cards.append(f"<article><h3>{item['id']} — {item['name']}</h3><p>{item['category']} · {item['status']}</p><div><img width=64 height=64 src=\"{image64}\"><img width=32 height=32 src=\"{image32}\"></div>{review_button} <button onclick=\"review('{item['id']}','pending')\">Régénérer</button></article>")
    path = ROOT / "gallery.html"
    path.write_text("<!doctype html><meta charset=utf-8><title>SSM asset gallery</title><style>body{background:#101820;color:#eef;font:15px system-ui}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:16px}article{padding:14px;background:#1a2934;border:1px solid #536775;border-radius:8px}img{image-rendering:pixelated;margin-right:16px}</style><h1>Solar System Mining assets</h1><main>"+"".join(cards)+"</main><script>async function review(id,status){await fetch('http://127.0.0.1:8000/tasks/'+id+'/review',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({status})});location.reload()}</script>")
    return path
