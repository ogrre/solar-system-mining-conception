"""Run repeatable, local ComfyUI T01 model comparisons at a fixed prompt and seed."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx
import psutil
import yaml
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
PROMPT = (
    "A professional AAA sci-fi real-time strategy game technology icon depicting a realistic heavy-lift orbital launch rocket "
    "lifting off from an industrial launchpad, detailed white and dark steel rocket body, bright orange engine exhaust, "
    "dramatic cinematic lighting, deep dark background, subtle electric blue accents, realistic metallic materials, "
    "strong readable silhouette, highly detailed 3D game artwork, centered composition, no text, no logo, no border, square image."
)
SEED = 20261216
MODELS = ("flux2-klein-base", "z-image-turbo", "dreamshaper-xl")
MODEL_FILES = {
    "flux2-klein-base": [
        "models/diffusion_models/flux-2-klein-base-4b.safetensors",
        "models/text_encoders/qwen_3_4b.safetensors",
        "models/vae/flux2-vae.safetensors",
    ],
    "z-image-turbo": [
        "models/diffusion_models/z_image_turbo_bf16.safetensors",
        "models/text_encoders/qwen_3_4b.safetensors",
        "models/vae/ae.safetensors",
    ],
    "dreamshaper-xl": [
        "models/diffusers/dreamshaper-xl-1-0/unet/diffusion_pytorch_model.fp16.safetensors",
        "models/diffusers/dreamshaper-xl-1-0/text_encoder/model.fp16.safetensors",
        "models/diffusers/dreamshaper-xl-1-0/text_encoder_2/model.fp16.safetensors",
        "models/diffusers/dreamshaper-xl-1-0/vae/diffusion_pytorch_model.fp16.safetensors",
    ],
}
MODEL_SOURCES = {
    "flux2-klein-base": {"display_name": "FLUX.2 Klein 4B Base", "upstream_repo": "black-forest-labs/FLUX.2-klein-4B", "comfyui_weights_repo": "Comfy-Org/flux2-klein", "revision": "local safetensors SHA-256 recorded per run", "license": "Apache-2.0"},
    "z-image-turbo": {"display_name": "Z-Image Turbo", "upstream_repo": "Tongyi-MAI/Z-Image-Turbo", "comfyui_weights_repo": "Comfy-Org/Z-Image-Turbo", "revision": "main; weight checksum recorded per run", "license": "Apache-2.0"},
    "dreamshaper-xl": {"display_name": "DreamShaper XL 1.0", "upstream_repo": "Lykon/dreamshaper-xl-1-0", "revision": "41e6644", "license": "OpenRAIL++; SDXL-derived restrictions apply"},
}


def config() -> dict[str, Any]:
    data = yaml.safe_load((ROOT / "config/settings.yaml").read_text())
    if os.getenv("COMFYUI_URL"):
        data["comfyui_url"] = os.environ["COMFYUI_URL"]
    return data


def comfy_processes() -> list[psutil.Process]:
    found = []
    for proc in psutil.process_iter(["cmdline"]):
        command = " ".join(proc.info.get("cmdline") or []).lower()
        if "main.py" in command and "comfyui" in command:
            found.append(proc)
    return found


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def workflow(model: str, prompt: str, reference: Path | None, prefix: str) -> dict[str, Any]:
    path = ROOT / "workflows/benchmarks" / f"{model}.json"
    graph = json.loads(path.read_text())
    if model == "flux2-klein-base":
        graph["4"]["inputs"]["text"] = prompt
        graph["7"]["inputs"]["noise_seed"] = SEED
        if reference:
            graph["14"]["inputs"]["image"] = "reference.png"
            graph["8"]["inputs"]["positive"] = ["16", 0]
        else:
            for node_id in ("14", "15", "16"):
                graph.pop(node_id, None)
            graph["8"]["inputs"]["positive"] = ["4", 0]
        graph["13"]["inputs"]["filename_prefix"] = prefix
    elif model == "z-image-turbo":
        graph["5"]["inputs"]["text"] = prompt
        graph["8"]["inputs"]["seed"] = SEED
        graph["10"]["inputs"]["filename_prefix"] = prefix
    elif model == "dreamshaper-xl":
        graph["2"]["inputs"]["text"] = prompt
        graph["5"]["inputs"]["seed"] = SEED
        graph["7"]["inputs"]["filename_prefix"] = prefix
    return graph


def run_one(model: str, with_reference: bool, reference_path: Path | None) -> Path:
    cfg = config()
    base = ROOT / "benchmarks/t01" / model / ("with-reference" if with_reference else "without-reference")
    base.mkdir(parents=True, exist_ok=True)
    reference = reference_path if with_reference else None
    if with_reference and (reference is None or not reference.is_file()):
        raise FileNotFoundError(f"Reference image is required: {reference}")
    prefix = f"ssm_benchmark_{model}_{'ref' if reference else 'no_ref'}"
    graph = workflow(model, PROMPT, reference, prefix)
    processes = comfy_processes()
    peak_rss = max((p.memory_info().rss for p in processes), default=0)
    peak_system_used = psutil.virtual_memory().used
    started_at = datetime.now(timezone.utc)
    started = time.monotonic()
    comfy_stats: dict[str, Any] = {}
    with httpx.Client(timeout=60) as client:
        stats_response = client.get(f"{cfg['comfyui_url']}/system_stats")
        stats_response.raise_for_status()
        comfy_stats = stats_response.json()
        if reference:
            response = client.post(
                f"{cfg['comfyui_url']}/upload/image",
                files={"image": ("reference.png", reference.read_bytes(), "image/png")},
                data={"type": "input", "overwrite": "true"},
            )
            response.raise_for_status()
            graph["14"]["inputs"]["image"] = response.json()["name"]
        response = client.post(f"{cfg['comfyui_url']}/prompt", json={"prompt": graph})
        if response.is_error:
            raise RuntimeError(f"ComfyUI rejected {model}: {response.status_code} {response.text}")
        prompt_id = response.json()["prompt_id"]
        deadline = time.monotonic() + 7200
        output_info: dict[str, Any] | None = None
        while time.monotonic() < deadline:
            for proc in processes:
                try:
                    peak_rss = max(peak_rss, proc.memory_info().rss)
                except (psutil.Error, OSError):
                    pass
            peak_system_used = max(peak_system_used, psutil.virtual_memory().used)
            time.sleep(float(cfg.get("poll_interval", 3)))
            response = client.get(f"{cfg['comfyui_url']}/history/{prompt_id}")
            response.raise_for_status()
            history = response.json().get(prompt_id, {})
            status = history.get("status", {})
            if status.get("status_str") == "error":
                raise RuntimeError(f"ComfyUI failed {model}: {json.dumps(status, ensure_ascii=False)}")
            for output in history.get("outputs", {}).values():
                images = output.get("images", [])
                if images:
                    output_info = images[0]
                    break
            if output_info:
                break
        if not output_info:
            raise TimeoutError(f"ComfyUI timed out for {model}; prompt_id={prompt_id}")
        response = client.get(f"{cfg['comfyui_url']}/view", params=output_info)
        response.raise_for_status()
        raw_path = base / "raw-1024.png"
        raw_path.write_bytes(response.content)
        free = client.post(f"{cfg['comfyui_url']}/free", json={"unload_models": True, "free_memory": True})
        free.raise_for_status()

    with Image.open(raw_path) as source:
        source.verify()
    with Image.open(raw_path) as source:
        if source.size != (1024, 1024):
            raise ValueError(f"Expected 1024x1024 from {model}, got {source.size}")
        image = source.convert("RGBA")
    frame_path = ROOT / cfg["frame"]
    if frame_path.is_file():
        with Image.open(frame_path) as frame:
            image.alpha_composite(ImageOps.fit(frame.convert("RGBA"), image.size, method=Image.Resampling.LANCZOS))
    image.save(base / "1024.png", optimize=True)
    for size in (64, 32):
        image.resize((size, size), Image.Resampling.LANCZOS).save(base / f"{size}.png", optimize=True)

    elapsed = time.monotonic() - started
    inventory_path = ROOT / "comfyui/models/benchmark-models.json"
    inventory = json.loads(inventory_path.read_text()) if inventory_path.exists() else {}
    model_info = inventory.get("models", {}).get(model, {})
    weight_files = []
    for relative in MODEL_FILES[model]:
        path = ROOT / "comfyui" / relative
        if not path.is_file():
            raise FileNotFoundError(f"Benchmark weight is missing: {path}")
        weight_files.append({"path": relative, "bytes": path.stat().st_size, "sha256": file_sha256(path)})
    workflow_file = ROOT / "workflows/benchmarks" / f"{model}.json"
    comfy_revision_path = ROOT / "comfyui/.ssm-installed-revision"
    comfy_revision = comfy_revision_path.read_text().strip() if comfy_revision_path.exists() else None
    comfy_version = subprocess.run(
        ["git", "-C", str(ROOT / "comfyui"), "describe", "--tags", "--always"],
        capture_output=True, text=True, check=False,
    ).stdout.strip() or None
    runtime_log = ROOT / "logs/comfyui.log"
    runtime_evidence = []
    if runtime_log.exists():
        runtime_evidence = [
            line.strip() for line in runtime_log.read_text(errors="replace").splitlines()[-250:]
            if any(term in line.lower() for term in ("device: mps", "load device: mps", "model weight dtype", "out of memory", "nan"))
        ][-20:]
    workflow_params = {
        "flux2-klein-base": {"model": "FLUX.2 Klein 4B Base", "precision": "BF16 model and encoder weights", "quantization": "none", "vae": "flux2-vae.safetensors", "text_encoder": "qwen_3_4b.safetensors, type flux2", "sampler": "euler", "scheduler": "Flux2Scheduler", "steps": 20, "guidance": 5, "denoise": "not applicable (text-to-image full noise)", "reference_conditioning": "ReferenceLatent; reference latent added to conditioning, no strength parameter" if reference else "disabled"},
        "z-image-turbo": {"model": "Z-Image Turbo", "precision": "BF16", "quantization": "none", "vae": "ae.safetensors", "text_encoder": "qwen_3_4b.safetensors, type lumina2", "sampler": "res_multistep", "scheduler": "simple", "steps": 8, "guidance": 1, "denoise": 1, "reference_conditioning": "not used; official workflow is text-to-image"},
        "dreamshaper-xl": {"model": "DreamShaper XL 1.0", "precision": "FP16 model/encoder/VAE weights", "quantization": "none", "vae": "official DreamShaper XL VAE", "text_encoder": "official SDXL CLIP-L + OpenCLIP bigG", "sampler": "DEIS", "scheduler": "normal discrete sigma schedule", "steps": 25, "guidance": 7.5, "denoise": 1, "reference_conditioning": "not used"},
    }[model]
    metadata = {
        "asset_id": "T01", "model_key": model,
        "model_source": {**MODEL_SOURCES[model], **model_info},
        "weight_files": weight_files, "comfyui_revision": comfy_revision,
        "comfyui_version": comfy_version, "comfyui_log_runtime_evidence": runtime_evidence,
        "workflow_sha256": file_sha256(workflow_file), "comfyui_system_stats": comfy_stats,
        "workflow": workflow_params, "prompt": PROMPT, "seed": SEED,
        "width": 1024, "height": 1024,
        "reference_path": reference.relative_to(ROOT.parent).as_posix() if reference else None,
        "reference_sha256": file_sha256(reference) if reference else None,
        "started_at_utc": started_at.isoformat(), "elapsed_seconds": round(elapsed, 2),
        "peak_comfyui_process_rss_mb": round(peak_rss / 1024**2, 1),
        "peak_system_used_mb": round(peak_system_used / 1024**2, 1),
        "output_files": {"raw_1024": "raw-1024.png", "framed_1024": "1024.png", "64": "64.png", "32": "32.png"},
    }
    (base / "run.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n")
    return base


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--models", default=",".join(MODELS))
    parser.add_argument("--with-reference", action="store_true", help="Also run the Klein native reference-conditioning A/B")
    args = parser.parse_args()
    models = [m.strip() for m in args.models.split(",") if m.strip()]
    unknown = set(models) - set(MODELS)
    if unknown:
        raise SystemExit(f"Unknown model(s): {', '.join(sorted(unknown))}")
    cfg = config()
    reference = ROOT / cfg["reference"]
    results = []
    for model in models:
        results.append(str(run_one(model, False, None)))
    if args.with_reference:
        if "flux2-klein-base" not in models:
            models.insert(0, "flux2-klein-base")
        results.append(str(run_one("flux2-klein-base", True, reference)))
    print(json.dumps({"seed": SEED, "prompt": PROMPT, "results": results}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
