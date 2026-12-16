"""Install ComfyUI natively on Apple Silicon and fetch only selected model files."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMFY = ROOT / "comfyui"


def run(*args: str, cwd: Path | None = None) -> None:
    subprocess.run(args, cwd=cwd, check=True)


def main() -> None:
    if sys.platform != "darwin" or os.uname().machine != "arm64":
        raise SystemExit("This installer is configured for native Apple Silicon macOS only.")
    py = sys.executable if sys.version_info[:2] in {(3, 12), (3, 13)} else (shutil.which("python3.12") or shutil.which("python3.13"))
    if not py:
        raise SystemExit("Python 3.12 or 3.13 is required for ComfyUI. Install it, then rerun make setup.")
    if not COMFY.exists():
        run("git", "clone", "https://github.com/Comfy-Org/ComfyUI.git", str(COMFY))
    venv_python = COMFY / ".venv/bin/python"
    if not venv_python.exists():
        run(py, "-m", "venv", str(COMFY / ".venv"))
        run(str(venv_python), "-m", "pip", "install", "--upgrade", "pip")
        # Official macOS ARM wheels expose torch.backends.mps; ComfyUI itself stays on macOS.
        run(str(venv_python), "-m", "pip", "install", "torch==2.7.1", "torchvision==0.22.1")
        run(str(venv_python), "-m", "pip", "install", "-r", "requirements.txt", cwd=COMFY)
    (COMFY / ".ssm-installed-revision").write_text(subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=COMFY, text=True).strip() + "\n")
    models = COMFY / "models"
    files = {
        models / "diffusion_models/flux-2-klein-base-4b.safetensors": "https://huggingface.co/Comfy-Org/flux2-klein/resolve/main/split_files/diffusion_models/flux-2-klein-base-4b.safetensors",
        models / "text_encoders/qwen_3_4b.safetensors": "https://huggingface.co/Comfy-Org/flux2-klein/resolve/main/split_files/text_encoders/qwen_3_4b.safetensors",
        models / "vae/flux2-vae.safetensors": "https://huggingface.co/Comfy-Org/flux2-dev/resolve/main/split_files/vae/flux2-vae.safetensors",
    }
    for path, url in files.items():
        if path.exists() and path.stat().st_size > 1_000_000:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        run("curl", "-fL", "--retry", "3", "--connect-timeout", "20", "-o", str(path), url)
    print(f"ComfyUI installed at {COMFY}; model files total about 15 GB.")


if __name__ == "__main__":
    main()
