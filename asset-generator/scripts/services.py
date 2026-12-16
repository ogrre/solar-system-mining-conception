from __future__ import annotations

import signal
import subprocess
import sys
import time
import urllib.request
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def reachable(url: str) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=1):
            return True
    except Exception:
        return False


def start() -> None:
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "logs").mkdir(exist_ok=True)
    services = [
        ("api", "http://127.0.0.1:8000/health", [str(ROOT / ".venv/bin/python"), "-m", "uvicorn", "ssm_assets.api:app", "--host", "127.0.0.1", "--port", "8000"], ROOT),
        ("comfyui", "http://127.0.0.1:8188/system_stats", [str(ROOT / "comfyui/.venv/bin/python"), "main.py", "--listen", "127.0.0.1"], ROOT / "comfyui"),
    ]
    started: list[tuple[str, str, int]] = []
    for name, url, cmd, cwd in services:
        if reachable(url):
            print(f"Reuse running {name} service at {url}")
            continue
        if not Path(cmd[0]).exists():
            raise SystemExit(f"Missing runtime for {name}; run make setup first")
        log_file = (ROOT / f"logs/{name}.log").open("a")
        process = subprocess.Popen(cmd, cwd=cwd, stdout=log_file, stderr=subprocess.STDOUT, start_new_session=True)
        (ROOT / f"data/{name}.pid").write_text(f"{process.pid}\n")
        print(f"Started {name} pid={process.pid}")
        started.append((name, url, process.pid))
    for name, url, pid in started:
        deadline = time.monotonic() + (120 if name == "comfyui" else 30)
        while time.monotonic() < deadline:
            if reachable(url):
                print(f"Ready {name} at {url}")
                break
            try:
                import psutil
                if not psutil.pid_exists(pid):
                    raise SystemExit(f"{name} exited during startup; inspect logs/{name}.log")
            except ImportError:
                pass
            time.sleep(1)
        else:
            raise SystemExit(f"Timed out waiting for {name} at {url}; inspect logs/{name}.log")


def stop() -> None:
    # Ask the worker to finish its current image before stopping the managed API.
    try:
        request = urllib.request.Request("http://127.0.0.1:8000/stop", data=b"{}", headers={"Content-Type": "application/json"}, method="POST")
        urllib.request.urlopen(request, timeout=2).read()
        deadline = time.monotonic() + 1800
        while time.monotonic() < deadline:
            try:
                with urllib.request.urlopen("http://127.0.0.1:8000/status", timeout=2) as response:
                    if not json.loads(response.read()).get("running"):
                        break
            except Exception:
                break
            time.sleep(2)
    except Exception:
        pass
    for name in ("api", "comfyui"):
        pid_file = ROOT / f"data/{name}.pid"
        if not pid_file.exists():
            continue
        try:
            pid = int(pid_file.read_text().strip())
            import psutil
            proc = psutil.Process(pid)
            proc.send_signal(signal.SIGTERM)
            try:
                proc.wait(timeout=10)
            except psutil.TimeoutExpired:
                proc.send_signal(signal.SIGKILL)
        except (ValueError, ProcessLookupError, OSError):
            pass
        finally:
            pid_file.unlink(missing_ok=True)
        print(f"Stopped managed {name} service")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in {"start", "stop"}:
        raise SystemExit("Usage: services.py start|stop")
    globals()[sys.argv[1]]()
