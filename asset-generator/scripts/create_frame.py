from pathlib import Path

from PIL import Image, ImageDraw


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    out = root / "input/frame.png"
    if out.exists():
        return
    im = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # Shared neutral frame: dark inset, machined silver rails, clipped RTS corners.
    d.rounded_rectangle((7, 7, 504, 504), radius=54, fill=(19, 28, 35, 242), outline=(153, 177, 190, 255), width=7)
    d.rounded_rectangle((17, 17, 494, 494), radius=46, outline=(66, 86, 98, 255), width=8)
    d.rounded_rectangle((28, 28, 483, 483), radius=38, outline=(9, 15, 20, 230), width=8)
    # Transparent central opening remains clear for alpha compositing.
    d.rounded_rectangle((36, 36, 475, 475), radius=32, fill=(0, 0, 0, 0))
    for x, y in ((29, 29), (483, 29), (29, 483), (483, 483)):
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(194, 208, 215, 255))
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, optimize=True)


if __name__ == "__main__":
    main()
