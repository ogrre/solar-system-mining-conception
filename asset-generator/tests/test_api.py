import json

from fastapi.testclient import TestClient

from ssm_assets import core
from ssm_assets.api import app


def test_health_and_catalog_endpoints(tmp_path, monkeypatch):
    root = tmp_path / "asset-generator"
    root.mkdir()
    monkeypatch.setattr(core, "ROOT", root)
    (root / "config").mkdir()
    (root / "input").mkdir()
    (root / "config/settings.yaml").write_text("catalog: input/catalog.json\ndatabase: data/tasks.sqlite3\n")
    (root / "input/catalog.json").write_text(json.dumps({"nodes": [{"id": "T01", "name": "Test", "category": "Only", "description": "test"}], "categories": ["Only"]}))
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/catalog").json() == {"technologies": 1, "categories": 1}
