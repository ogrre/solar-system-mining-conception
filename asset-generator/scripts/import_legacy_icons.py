from __future__ import annotations

import shutil
from pathlib import Path

from PIL import Image

from ssm_assets.core import ROOT, catalog, db


def valid_png(path: Path, size: int) -> bool:
    try:
        with Image.open(path) as image:
            image.verify()
        with Image.open(path) as image:
            return image.format == "PNG" and image.size == (size, size)
    except (OSError, ValueError):
        return False


def main() -> None:
    nodes, _ = catalog()
    project = ROOT.parent
    con = db()
    imported: list[str] = []
    for node in nodes:
        asset_id = node["id"]
        sources = {size: project / "icons/technologies" / f"{asset_id}-{size}.png" for size in (32, 64)}
        if not all(path.exists() for path in sources.values()):
            continue
        if not all(valid_png(sources[size], size) for size in (32, 64)):
            raise ValueError(f"Legacy icon pair for {asset_id} must be valid PNGs at 32 and 64 pixels")
        for size in (32, 64):
            target = ROOT / f"assets/{size}x{size}/technologies/{asset_id}.png"
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                if not valid_png(target, size):
                    raise ValueError(f"Refusing to overwrite invalid managed icon: {target}")
                continue
            shutil.copy2(sources[size], target)
        con.execute(
            "INSERT OR IGNORE INTO tasks(id,category,kind,status,attempts) VALUES(?,?,'technology','completed',0)",
            (asset_id, node["category"]),
        )
        imported.append(asset_id)
    con.commit()
    print("Imported existing validated icons: " + (", ".join(imported) if imported else "none"))


if __name__ == "__main__":
    main()
