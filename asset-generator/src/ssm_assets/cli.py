from __future__ import annotations

import argparse
import json
import platform
import shutil
import subprocess
import urllib.request

from .core import ROOT, catalog, create_manifest, db, enqueue, gallery_html, run, settings


def doctor() -> int:
    import psutil
    report: dict[str, object] = {"platform": platform.platform(), "python": platform.python_version(), "disk_free_gb": round(shutil.disk_usage(ROOT).free / 1024**3, 1), "ram_total_gb": round(psutil.virtual_memory().total / 1024**3, 1), "comfyui_native_install": (ROOT / "comfyui/main.py").exists()}
    for service, url in (("ollama", settings()["ollama_url"] + "/api/tags"), ("comfyui", settings()["comfyui_url"] + "/system_stats"), ("n8n", settings()["n8n_url"] + "/healthz"), ("fastapi", settings()["api_url"] + "/health")):
        try:
            with urllib.request.urlopen(url, timeout=3) as r:
                report[service] = {"reachable": True, "status": r.status}
                if service == "ollama":
                    report["ollama_models"] = [x["name"] for x in json.loads(r.read()).get("models", [])]
        except Exception as exc:
            report[service] = {"reachable": False, "error": str(exc)}
    comfy_python = ROOT / "comfyui/.venv/bin/python"
    if comfy_python.exists():
        probe = subprocess.run([str(comfy_python), "-c", "import torch; print(torch.__version__); print(torch.backends.mps.is_available())"], capture_output=True, text=True, timeout=15)
        values = probe.stdout.splitlines()
        report["torch"] = values[0] if values else "unavailable"
        report["mps_available"] = len(values) > 1 and values[1].strip() == "True"
        if probe.returncode:
            report["torch_error"] = probe.stderr[-1000:]
    else:
        report["torch"] = "ComfyUI environment not installed"
        report["mps_available"] = False
    try:
        nodes, cats = catalog()
        report["catalog"] = {"valid": True, "technologies": len(nodes), "categories": len(cats)}
    except Exception as exc:
        report["catalog"] = {"valid": False, "error": str(exc)}
    docker = shutil.which("docker")
    if docker:
        try:
            subprocess.run([docker, "info"], check=True, capture_output=True, timeout=5)
            report["docker"] = {"installed": True, "daemon": True}
        except Exception as exc:
            report["docker"] = {"installed": True, "daemon": False, "error": str(exc)}
    else:
        report["docker"] = {"installed": False}
    report["comfyui_python"] = shutil.which("python3.12") or shutil.which("python3.13") or "Python 3.12/3.13 not found"
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


def main() -> None:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor")
    gen = sub.add_parser("generate"); gen.add_argument("--ids")
    reg = sub.add_parser("regenerate"); reg.add_argument("id")
    sub.add_parser("resume"); sub.add_parser("status"); sub.add_parser("gallery")
    args = parser.parse_args()
    if args.command == "doctor":
        raise SystemExit(doctor())
    if args.command == "generate":
        summary = run(args.ids.split(",") if args.ids else None)
        create_manifest()
        gallery_html()
        print(json.dumps(summary))
    elif args.command == "regenerate":
        enqueue([args.id], force=True); print(json.dumps(run([args.id], resume=True))); create_manifest(); gallery_html()
    elif args.command == "resume":
        print(json.dumps(run(resume=True))); create_manifest(); gallery_html()
    elif args.command == "status":
        print(json.dumps({r["status"]: r["n"] for r in db().execute("SELECT status,count(*) n FROM tasks GROUP BY status")}, indent=2))
    elif args.command == "gallery":
        print(gallery_html())


if __name__ == "__main__":
    main()
