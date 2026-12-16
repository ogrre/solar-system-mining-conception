import json

import pytest
from PIL import Image

from ssm_assets import core


def setup_root(tmp_path, monkeypatch):
    root = tmp_path / "asset-generator"
    root.mkdir()
    monkeypatch.setattr(core, "ROOT", root)
    (root / "config").mkdir()
    (root / "config/settings.yaml").write_text("catalog: input/catalog.json\ndatabase: data/tasks.sqlite3\nreference: input/reference.png\nframe: input/reference-frame.png\nimage_size: 1024\nrequest_timeout: 5\n")
    (root / "config/categories.yaml").write_text("Test: {slug: test, color: '#ffffff'}\n")
    (root / "input").mkdir()
    return root


def test_catalog_is_dynamic_and_validated(tmp_path, monkeypatch):
    root = setup_root(tmp_path, monkeypatch)
    (root / "input/catalog.json").write_text(json.dumps({"nodes": [{"id": "T99", "name": "Technology", "category": "Test", "description": "A test", "prerequisites": "T01"}], "categories": ["Test"]}))
    nodes, cats = core.catalog()
    assert nodes[0]["id"] == "T99"
    assert cats == ["Test"]


def test_invalid_catalog_duplicate_id_rejected(tmp_path, monkeypatch):
    root = setup_root(tmp_path, monkeypatch)
    node = {"id": "T01", "name": "X", "category": "Test", "description": "x"}
    (root / "input/catalog.json").write_text(json.dumps({"nodes": [node, node], "categories": ["Test"]}))
    with pytest.raises(ValueError, match="Duplicate"):
        core.catalog()


def test_postprocess_outputs_exact_square_sizes_and_protects_original(tmp_path, monkeypatch):
    root = setup_root(tmp_path, monkeypatch)
    src = tmp_path / "source.png"
    Image.new("RGB", (512, 512), "navy").save(src)
    core.save_outputs(src, "T01", "Test")
    assert Image.open(root / "assets/review/T01.png").size == (512, 512)
    assert Image.open(root / "assets/review/64x64/technologies/T01.png").size == (64, 64)
    assert Image.open(root / "assets/review/32x32/technologies/T01.png").size == (32, 32)
    original = core.output_path("T01")
    original.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (64, 64), "red").save(original)
    assert Image.open(original).getpixel((0, 0)) == (255, 0, 0)


def test_postprocess_preserves_1024_source_and_ignores_old_generated_frame(tmp_path, monkeypatch):
    root = setup_root(tmp_path, monkeypatch)
    (root / "input").mkdir(exist_ok=True)
    Image.new("RGBA", (512, 512), "red").save(root / "input/frame.png")
    src = tmp_path / "source.png"
    Image.new("RGB", (1024, 1024), "navy").save(src)
    core.save_outputs(src, "T01", "Test")
    result = Image.open(root / "assets/review/T01.png")
    assert result.size == (1024, 1024)
    assert result.getpixel((256, 256))[:3] == (0, 0, 128)


def test_non_square_images_rejected(tmp_path, monkeypatch):
    setup_root(tmp_path, monkeypatch)
    src = tmp_path / "source.png"
    Image.new("RGB", (512, 300), "navy").save(src)
    with pytest.raises(ValueError, match="square"):
        core.save_outputs(src, "T01", "Test")


def test_specific_queue_does_not_add_category_jobs(tmp_path, monkeypatch):
    root = setup_root(tmp_path, monkeypatch)
    node = {"id": "T99", "name": "Technology", "category": "Test", "description": "A test"}
    (root / "input/catalog.json").write_text(json.dumps({"nodes": [node], "categories": ["Test"]}))
    assert core.enqueue(["T99"]) == 1
    rows = core.db().execute("SELECT id,kind FROM tasks").fetchall()
    assert [(row["id"], row["kind"]) for row in rows] == [("T99", "technology")]


def test_generation_preflight_fails_before_queueing(tmp_path, monkeypatch):
    root = setup_root(tmp_path, monkeypatch)
    (root / "config/settings.yaml").write_text(
        (root / "config/settings.yaml").read_text()
        + "ollama_url: http://127.0.0.1:11434\ncomfyui_url: http://127.0.0.1:8188\n"
    )
    node = {"id": "T99", "name": "Technology", "category": "Test", "description": "A test"}
    (root / "input/catalog.json").write_text(json.dumps({"nodes": [node], "categories": ["Test"]}))

    def unavailable(*args, **kwargs):
        raise core.httpx.ConnectError("connection refused")

    monkeypatch.setattr(core.httpx, "get", unavailable)
    with pytest.raises(RuntimeError, match="Start the local services with `make start`"):
        core.run(["T99"])
    assert core.db().execute("SELECT count(*) FROM tasks").fetchone()[0] == 0


def test_sync_derives_catalog_paths_colors_reference_and_status(tmp_path, monkeypatch):
    root = setup_root(tmp_path, monkeypatch)
    project = root.parent
    node = {"id": "T99", "name": "T99 — Example", "category": "Test", "description": "Meaning", "prerequisites": "T01"}
    (root / "input/catalog.json").write_text(json.dumps({"nodes": [node], "categories": ["Test"]}))
    (project / "icons/technologies").mkdir(parents=True)
    Image.new("RGB", (64, 64), "navy").save(project / "icons/technologies/T99-64.png")
    Image.new("RGB", (32, 32), "navy").save(project / "icons/technologies/T99-32.png")
    (project / "assets").mkdir()
    (project / "assets/asset-catalog.json").write_text(json.dumps({
        "reference_image": "reference.png",
        "categories": [{"id": "old-slug", "name": "Test", "color": "electric blue", "visual_subject": "test emblem"}],
        "technologies": [{"id": "T99", "status": "validated", "visual_subject": "test hardware", "color": "electric blue"}],
    }))
    result = core.sync_asset_catalog()
    tech = result["technologies"][0]
    assert result["reference_image"] is None
    assert result["categories"][0]["id"] == "test"
    assert result["categories"][0]["color_hex"] == "#ffffff"
    assert tech["status"] == "completed"
    assert tech["review_status"] == "validated"
    assert tech["files"]["64"] == "icons/technologies/T99-64.png"
    assert "no frame or border" in tech["prompt"]
