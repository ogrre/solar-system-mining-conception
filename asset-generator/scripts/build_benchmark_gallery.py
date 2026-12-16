"""Build a self-contained local review page for the T01 model benchmark."""

from __future__ import annotations

import html
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BENCHMARK = ROOT / "benchmarks/t01"
REFERENCE = ROOT / "input/reference.png"
PROMPT = (
    "A professional AAA sci-fi real-time strategy game technology icon depicting a realistic heavy-lift orbital launch rocket "
    "lifting off from an industrial launchpad, detailed white and dark steel rocket body, bright orange engine exhaust, "
    "dramatic cinematic lighting, deep dark background, subtle electric blue accents, realistic metallic materials, "
    "strong readable silhouette, highly detailed 3D game artwork, centered composition, no text, no logo, no border, square image."
)
RUNS = [
    ("FLUX.2 Klein Base · sans référence", "flux2-klein-base/without-reference"),
    ("Z-Image Turbo · sans référence", "z-image-turbo/without-reference"),
    ("DreamShaper XL · sans référence", "dreamshaper-xl/without-reference"),
    ("FLUX.2 Klein Base · avec référence", "flux2-klein-base/with-reference"),
]


def fmt_seconds(value: float) -> str:
    minutes, seconds = divmod(round(value), 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours} h {minutes:02} min {seconds:02} s"
    return f"{minutes} min {seconds:02} s"


def main() -> None:
    with Image.open(REFERENCE) as image:
        source = image.convert("RGBA")
    reference_dir = BENCHMARK / "reference"
    reference_dir.mkdir(parents=True, exist_ok=True)
    for size in (1024, 64, 32):
        source.resize((size, size), Image.Resampling.LANCZOS).save(
            reference_dir / f"{size}.png", format="PNG", optimize=True
        )

    cards: list[str] = []
    rows: list[str] = []
    for title, relative in RUNS:
        folder = BENCHMARK / relative
        run_path = folder / "run.json"
        if not run_path.is_file():
            raise SystemExit(f"Benchmark result is missing: {run_path}")
        metadata = json.loads(run_path.read_text())
        for size in (1024, 64, 32):
            output = folder / f"{size}.png"
            if not output.is_file():
                raise SystemExit(f"Benchmark image is missing: {output}")
            with Image.open(output) as image:
                if image.size != (size, size):
                    raise SystemExit(f"Expected {size}x{size}, got {image.size}: {output}")
        cards.append(
            f'''<article class="card">
              <h2>{html.escape(title)}</h2>
              <p class="metrics">Temps : {fmt_seconds(metadata["elapsed_seconds"])} · Pic RSS ComfyUI : {metadata["peak_comfyui_process_rss_mb"]:,.0f} Mo · Mémoire système utilisée : {metadata["peak_system_used_mb"]:,.0f} Mo</p>
              <div class="images">
                <figure class="large"><a href="{html.escape(relative)}/1024.png"><img src="{html.escape(relative)}/1024.png" alt="{html.escape(title)} en 1024 px"></a><figcaption>1024 × 1024 · image finale avec cadre</figcaption></figure>
                <figure><a href="{html.escape(relative)}/64.png"><img class="pixel64" src="{html.escape(relative)}/64.png" alt="{html.escape(title)} en 64 px"></a><figcaption>64 × 64</figcaption></figure>
                <figure><a href="{html.escape(relative)}/32.png"><img class="pixel32" src="{html.escape(relative)}/32.png" alt="{html.escape(title)} en 32 px"></a><figcaption>32 × 32</figcaption></figure>
              </div>
              <details><summary>Image brute sans cadre et paramètres</summary>
                <img class="raw" src="{html.escape(relative)}/raw-1024.png" alt="Image brute sans cadre">
                <p><a href="{html.escape(relative)}/run.json">Ouvrir run.json</a> · seed {metadata["seed"]} · {metadata["width"]} × {metadata["height"]} · {html.escape(str(metadata["workflow"].get("sampler")))} / {html.escape(str(metadata["workflow"].get("scheduler")))} · {metadata["workflow"].get("steps")} étapes · guidance {metadata["workflow"].get("guidance")}</p>
              </details>
            </article>'''
        )
        workflow = metadata["workflow"]
        rows.append(
            f"<tr><th>{html.escape(title)}</th><td>{fmt_seconds(metadata['elapsed_seconds'])}</td><td>{metadata['peak_comfyui_process_rss_mb']:,.0f} Mo</td><td>{metadata['peak_system_used_mb']:,.0f} Mo</td><td>{workflow.get('steps')}</td><td>{workflow.get('guidance')}</td></tr>"
        )

    reference_card = '''<article class="card reference"><h2>Référence artistique</h2>
      <div class="images">
        <figure class="large"><a href="../../input/reference.png"><img src="reference/1024.png" alt="Référence artistique en 1024 px"></a><figcaption>1024 × 1024 · source originale 1254 × 1254</figcaption></figure>
        <figure><a href="reference/64.png"><img class="pixel64" src="reference/64.png" alt="Référence en 64 px"></a><figcaption>64 × 64</figcaption></figure>
        <figure><a href="reference/32.png"><img class="pixel32" src="reference/32.png" alt="Référence en 32 px"></a><figcaption>32 × 32</figcaption></figure>
      </div></article>'''

    document = f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Benchmark T01 — Solar System Mining</title>
<style>
:root{{color-scheme:dark;font:16px/1.5 system-ui,sans-serif;background:#0b1018;color:#e5edf8}}
body{{max-width:1500px;margin:0 auto;padding:24px}}h1{{margin-bottom:4px}}.intro,.metrics,figcaption{{color:#aab8ca}}.intro{{max-width:1000px}}
.card{{background:#121b28;border:1px solid #29384b;border-radius:12px;padding:18px;margin:22px 0}}.reference{{border-color:#3479bb}}
.images{{display:grid;grid-template-columns:minmax(260px,2fr) minmax(150px,1fr) minmax(150px,1fr);gap:18px;align-items:start}}
figure{{margin:0;text-align:center}}figure img{{display:block;max-width:100%;height:auto;margin:0 auto 8px;border:1px solid #35445a;background:#05080c}}
.large img{{width:min(100%,520px)}}.pixel64,.pixel32{{width:256px;image-rendering:pixelated}}.raw{{display:block;width:min(100%,760px);height:auto;margin-top:12px}}
table{{border-collapse:collapse;width:100%;margin:16px 0}}th,td{{border-bottom:1px solid #29384b;padding:8px;text-align:left}}summary{{cursor:pointer;color:#a8d7ff}}
@media(max-width:850px){{.images{{grid-template-columns:1fr 1fr}}.large{{grid-column:1/-1}}}}
</style></head><body>
<h1>Benchmark T01 — comparaison locale</h1>
<p class="intro">Les quatre rendus et la référence sont présentés à 1024, 64 et 32 px. La ligne 1024 inclut le cadre extrait; « image brute » montre le rendu ComfyUI avant cadre. Seed commune : 20261216. Aucun asset n’a été promu et le catalogue complet n’a pas été lancé.</p>
<p><strong>Prompt :</strong> {html.escape(PROMPT)}</p>
<h2>Mesures</h2><table><thead><tr><th>Essai</th><th>Durée</th><th>Pic RSS ComfyUI</th><th>Mémoire système utilisée</th><th>Étapes</th><th>Guidance</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
{reference_card}{''.join(cards)}
</body></html>'''
    destination = BENCHMARK / "index.html"
    destination.write_text(document)
    print(f"Benchmark gallery written to {destination}")


if __name__ == "__main__":
    main()
