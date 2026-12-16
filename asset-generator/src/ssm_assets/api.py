from __future__ import annotations

import threading
import shutil
import time

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .core import ROOT, STOP_REQUESTED, catalog, create_manifest, db, enqueue, gallery_html, run

app = FastAPI(title="Solar System Mining local asset generator", version="0.1.0")
app.mount("/assets", StaticFiles(directory="assets", check_dir=False), name="assets")
_worker: threading.Thread | None = None


class GenerateRequest(BaseModel):
    ids: list[str] | None = None
    force: bool = False


class ReviewRequest(BaseModel):
    status: str


@app.on_event("startup")
def resume_interrupted_queue() -> None:
    global _worker
    con = db()
    interrupted = [row[0] for row in con.execute("SELECT id FROM tasks WHERE status IN ('generating_prompt','generating_image','processing')")]
    if interrupted:
        STOP_REQUESTED.clear()
        _worker = threading.Thread(target=run, kwargs={"ids": interrupted, "resume": True}, daemon=True)
        _worker.start()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/catalog")
def get_catalog() -> dict[str, int]:
    nodes, categories = catalog()
    return {"technologies": len(nodes), "categories": len(categories)}


@app.post("/generate")
def generate(req: GenerateRequest) -> dict[str, object]:
    global _worker
    if _worker and _worker.is_alive():
        raise HTTPException(409, "Generation queue is already running")
    try:
        enqueue(req.ids, force=req.force)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    _worker = threading.Thread(target=run, kwargs={"ids": req.ids, "resume": True}, daemon=True)
    STOP_REQUESTED.clear()
    _worker.start()
    return {"queued": True, "ids": req.ids or "all missing assets"}


@app.post("/resume")
def resume() -> dict[str, str]:
    global _worker
    if _worker and _worker.is_alive():
        raise HTTPException(409, "Queue is already running")
    _worker = threading.Thread(target=run, kwargs={"resume": True}, daemon=True)
    STOP_REQUESTED.clear()
    _worker.start()
    return {"queued": "resume"}


@app.post("/stop")
def stop() -> dict[str, str]:
    STOP_REQUESTED.set()
    return {"status": "stop requested after current asset"}


@app.get("/tasks")
def tasks() -> list[dict[str, object]]:
    return [dict(r) for r in db().execute("SELECT * FROM tasks ORDER BY rowid")]


@app.get("/status")
def status() -> dict[str, object]:
    counts = {r["status"]: r["n"] for r in db().execute("SELECT status,count(*) n FROM tasks GROUP BY status")}
    return {"counts": counts, "running": bool(_worker and _worker.is_alive())}


@app.post("/tasks/{asset_id}/review")
def review(asset_id: str, req: ReviewRequest) -> dict[str, str]:
    if req.status not in {"completed", "pending"}:
        raise HTTPException(400, "status must be completed or pending")
    con = db()
    row = con.execute("SELECT kind FROM tasks WHERE id=? AND status='review'", (asset_id,)).fetchone()
    if not row:
        raise HTTPException(404, "No review task found")
    if req.status == "completed":
        kind = row["kind"]
        prefix = "categories" if kind == "category" else "technologies"
        source = ROOT / "assets/review" / f"{asset_id}.png"
        if not source.exists():
            raise HTTPException(404, "Review image is missing")
        dest = ROOT / "assets/originals" / prefix / f"{asset_id}.png"
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            history = ROOT / "assets/history"
            history.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dest, history / f"{asset_id}-{time.time_ns()}.png")
        for size in (64, 32):
            existing = ROOT / f"assets/{size}x{size}/{prefix}/{asset_id}.png"
            if existing.exists():
                history = ROOT / "assets/history"
                history.mkdir(parents=True, exist_ok=True)
                shutil.copy2(existing, history / f"{asset_id}-{size}x{size}-{time.time_ns()}.png")
        shutil.copy2(source, dest)
        for size in (64, 32):
            src = ROOT / f"assets/review/{size}x{size}/{prefix}/{asset_id}.png"
            dst = ROOT / f"assets/{size}x{size}/{prefix}/{asset_id}.png"
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    cur = con.execute("UPDATE tasks SET status=?,error=NULL,updated_at=CURRENT_TIMESTAMP WHERE id=? AND status='review'", (req.status, asset_id))
    con.commit()
    if not cur.rowcount:
        raise HTTPException(404, "No review task found")
    if req.status == "pending":
        try:
            enqueue([asset_id], force=True)
        except ValueError as exc:
            raise HTTPException(400, str(exc)) from exc
        global _worker
        if not (_worker and _worker.is_alive()):
            STOP_REQUESTED.clear()
            _worker = threading.Thread(target=run, kwargs={"ids": [asset_id], "resume": True}, daemon=True)
            _worker.start()
    create_manifest()
    return {"id": asset_id, "status": req.status}


@app.get("/gallery")
def gallery() -> FileResponse:
    return FileResponse(gallery_html())


@app.get("/manifest")
def manifest() -> dict[str, object]:
    return create_manifest()
