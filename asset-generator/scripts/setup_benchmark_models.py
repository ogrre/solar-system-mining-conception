"""Download only the weights needed for the local T01 model comparison."""

from __future__ import annotations

import json
import subprocess
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMFY = ROOT / "comfyui"
MODELS = COMFY / "models"


def download(repo: str, revision: str, filename: str, destination: Path, expected_size: int | None = None, minimum_size: int | None = None) -> None:
    if destination.exists() and expected_size and destination.stat().st_size == expected_size:
        return
    if destination.exists() and minimum_size and destination.stat().st_size >= minimum_size:
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    url = f"https://huggingface.co/{repo}/resolve/{revision}/{filename}"
    subprocess.run(
        ["curl", "-fL", "--retry", "8", "--retry-all-errors", "--retry-delay", "2", "--connect-timeout", "30", "-C", "-", "-o", str(destination), url],
        check=True,
    )
    if expected_size and destination.stat().st_size != expected_size:
        raise SystemExit(f"Incomplete model file {destination}: {destination.stat().st_size} bytes, expected {expected_size}")
    if not expected_size and destination.stat().st_size == 0:
        raise SystemExit(f"Empty model file: {destination}")


def main() -> None:
    free_gb = shutil.disk_usage(ROOT).free / 1024**3
    if free_gb < 35:
        raise SystemExit(f"Need at least 35 GB free to add benchmark models; found {free_gb:.1f} GB")

    z_repo = "Comfy-Org/Z-Image-Turbo"
    z_revision = "main"
    for filename, destination, expected_size in (
        ("split_files/diffusion_models/z_image_turbo_bf16.safetensors", MODELS / "diffusion_models/z_image_turbo_bf16.safetensors", 12_309_866_400),
    ):
        download(z_repo, z_revision, filename, destination, expected_size)
    download(z_repo, z_revision, "split_files/vae/ae.safetensors", MODELS / "vae/ae.safetensors", minimum_size=300_000_000)
    z_vae = MODELS / "vae/ae.safetensors"
    if not z_vae.exists():
        raise SystemExit(f"Download did not produce expected file: {z_vae}")

    dream_repo = "Lykon/dreamshaper-xl-1-0"
    dream_revision = "41e6644"
    dream_dir = MODELS / "diffusers/dreamshaper-xl-1-0"
    required = [
        "model_index.json", "scheduler/scheduler_config.json", "text_encoder/config.json",
        "text_encoder/model.fp16.safetensors", "text_encoder_2/config.json",
        "text_encoder_2/model.fp16.safetensors", "tokenizer/merges.txt",
        "tokenizer/special_tokens_map.json", "tokenizer/tokenizer_config.json", "tokenizer/vocab.json",
        "tokenizer_2/merges.txt", "tokenizer_2/special_tokens_map.json",
        "tokenizer_2/tokenizer_config.json", "tokenizer_2/vocab.json", "unet/config.json",
        "unet/diffusion_pytorch_model.fp16.safetensors", "vae/config.json",
        "vae/diffusion_pytorch_model.fp16.safetensors", "README.md",
    ]
    expected_sizes = {
        "model_index.json": 636,
        "README.md": 1_488,
        "scheduler/scheduler_config.json": 648,
        "text_encoder/config.json": 729,
        "text_encoder/model.fp16.safetensors": 246_144_152,
        "text_encoder_2/config.json": 741,
        "text_encoder_2/model.fp16.safetensors": 1_389_382_176,
        "tokenizer/merges.txt": 524_619,
        "tokenizer/special_tokens_map.json": 472,
        "tokenizer/tokenizer_config.json": 737,
        "tokenizer/vocab.json": 1_059_962,
        "tokenizer_2/merges.txt": 524_619,
        "tokenizer_2/special_tokens_map.json": 460,
        "tokenizer_2/tokenizer_config.json": 725,
        "tokenizer_2/vocab.json": 1_059_962,
        "unet/config.json": 1_867,
        "unet/diffusion_pytorch_model.fp16.safetensors": 5_135_149_760,
        "vae/config.json": 762,
        "vae/diffusion_pytorch_model.fp16.safetensors": 313_615_452,
    }
    for filename in required:
        download(dream_repo, dream_revision, filename, dream_dir / filename, expected_sizes.get(filename))
    if not (dream_dir / "model_index.json").exists():
        raise SystemExit("DreamShaper XL download is missing model_index.json")

    inventory = {
        "downloaded_at_utc": datetime.now(timezone.utc).isoformat(),
        "models": {
            "flux2-klein-base-4b": {
                "repo": "Comfy-Org/flux2-klein",
                "revision": "local installation from official main branch; see installed safetensors",
                "diffusion_weights_sha256": "9c5fed22b76baea749d88fc2abe3ad53245e7b21a0d353a762665eea00043b92",
                "precision": "BF16 weights; ComfyUI runtime log reports BF16 model weights and MPS device",
                "license": "Apache-2.0",
            },
            "z-image-turbo": {
                "repo": z_repo,
                "revision": z_revision,
                "weight_file_sha256": "108e591ea419cb178f4c5c8c08d6c53c44ea3d787733b2b82738cbbd1d7a39be",
                "precision": "BF16",
                "license": "Apache-2.0",
                "files": [
                    "models/diffusion_models/z_image_turbo_bf16.safetensors",
                    "models/text_encoders/qwen_3_4b.safetensors (shared local file)",
                    "models/vae/ae.safetensors",
                ],
            },
            "dreamshaper-xl-1-0": {
                "repo": dream_repo,
                "revision": dream_revision,
                "precision": "FP16 runtime cast from official Diffusers weights",
                "license": "OpenRAIL++; SDXL-derived restrictions apply; commercial use subject to license restrictions",
                "path": "models/diffusers/dreamshaper-xl-1-0",
            },
        },
    }
    (MODELS / "benchmark-models.json").write_text(json.dumps(inventory, indent=2) + "\n")
    print(json.dumps(inventory, indent=2))


if __name__ == "__main__":
    main()
