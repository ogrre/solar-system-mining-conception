from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VISION_HINTS = ("qwen3-vl", "qwen2.5vl", "llava", "minicpm-v", "gemma3")


def main() -> None:
    executable = shutil.which("ollama")
    if not executable:
        raise SystemExit("Ollama CLI not found; install Ollama and rerun make setup.")
    result = subprocess.run([executable, "list"], check=True, capture_output=True, text=True)
    installed = [line.split()[0] for line in result.stdout.splitlines()[1:] if line.strip()]
    model = next((name for name in installed if any(hint in name.lower() for hint in VISION_HINTS)), None)
    if model is None:
        model = "qwen3-vl:4b"
        if model not in installed:
            subprocess.run([executable, "pull", model], check=True)
    config = ROOT / "config/settings.yaml"
    content = config.read_text()
    import re
    content, n = re.subn(r"(?m)^ollama_model:.*$", f"ollama_model: {model}", content)
    if not n:
        raise SystemExit("Could not set ollama_model in config/settings.yaml")
    config.write_text(content)
    print(f"Using local Ollama vision model: {model}")


if __name__ == "__main__":
    main()
