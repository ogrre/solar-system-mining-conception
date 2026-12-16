"""Extract the common angular metallic border from the supplied square reference.

This is a deterministic local mask operation: it preserves source pixels and clears
the illustration and exterior, without calling an image service or repainting art.
"""

from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "input/reference.png"
DESTINATION = ROOT / "input/reference-frame.png"


def main() -> None:
    if DESTINATION.exists():
        raise SystemExit(f"Refusing to overwrite existing frame: {DESTINATION}")
    with Image.open(SOURCE) as source:
        if source.width != source.height:
            raise SystemExit(f"Expected a square reference image, got {source.size}")
        rgb = source.convert("RGB")
        width, height = rgb.size

    # Clear near-black exterior connected to the canvas edge. The frame's bright
    # metal and blue lighting stop the flood fill; the inner scene stays enclosed.
    exterior = rgb.copy()
    marker = (255, 0, 255)
    edge = set()
    edge.update((x, 0) for x in range(width))
    edge.update((x, height - 1) for x in range(width))
    edge.update((0, y) for y in range(height))
    edge.update((width - 1, y) for y in range(height))
    for point in edge:
        pixel = exterior.getpixel(point)
        if pixel != marker and max(pixel) <= 18:
            ImageDraw.floodfill(exterior, point, marker, thresh=18)
    alpha = Image.frombytes(
        "L", (width, height),
        bytes(0 if pixel == marker else 255 for pixel in exterior.getdata()),
    )

    # This octagonal opening lands just inside the luminous blue inner rim.
    inner = [
        (round(width * 0.083), round(height * 0.087)),
        (round(width * 0.917), round(height * 0.087)),
        (round(width * 0.932), round(height * 0.103)),
        (round(width * 0.950), round(height * 0.911)),
        (round(width * 0.911), round(height * 0.932)),
        (round(width * 0.089), round(height * 0.932)),
        (round(width * 0.068), round(height * 0.911)),
        (round(width * 0.050), round(height * 0.103)),
    ]
    draw = ImageDraw.Draw(alpha)
    draw.polygon(inner, fill=0)
    frame = rgb.convert("RGBA")
    frame.putalpha(alpha)
    frame.save(DESTINATION, format="PNG", optimize=True)
    print(f"Saved transparent frame: {DESTINATION} ({width}x{height})")


if __name__ == "__main__":
    main()
