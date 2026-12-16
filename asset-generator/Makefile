PY=.venv/bin/python
PYTHON ?= python3.12
PIP=.venv/bin/pip

.PHONY: setup doctor start stop test preview generate resume status gallery regenerate comfyui benchmark-setup benchmark benchmark-gallery
setup:
	$(PYTHON) -m venv .venv
	$(PIP) install -e '.[dev]'
	@mkdir -p data logs assets/originals assets/64x64/technologies assets/64x64/categories assets/32x32/technologies assets/32x32/categories prompts
	@cp ../docs/conception/exports/arbre-technologique.json input/arbre-technologique.json
	$(PY) scripts/import_legacy_icons.py
	$(PY) scripts/sync_asset_catalog.py
	$(PY) scripts/setup_ollama.py
	$(PY) scripts/setup_comfyui.py

doctor:
	$(PY) -m ssm_assets.cli doctor

start:
	$(PY) scripts/services.py start

stop:
	$(PY) scripts/services.py stop

test:
	$(PY) -m pytest

preview: start
	$(PY) -m ssm_assets.cli generate --ids T01,T03,T04

generate:
	$(PY) -m ssm_assets.cli generate

resume:
	$(PY) -m ssm_assets.cli resume

status:
	$(PY) -m ssm_assets.cli status

gallery:
	$(PY) -m ssm_assets.cli gallery
	@open gallery.html

regenerate:
	@test -n "$(ID)" || (echo 'Usage: make regenerate ID=T02' && exit 2)
	$(PY) -m ssm_assets.cli regenerate $(ID)

comfyui:
	cd comfyui && .venv/bin/python main.py --listen 127.0.0.1

benchmark-setup:
	comfyui/.venv/bin/python scripts/setup_benchmark_models.py

benchmark:
	$(PY) scripts/benchmark_t01.py --with-reference
	$(PY) scripts/build_benchmark_gallery.py

benchmark-gallery:
	$(PY) scripts/build_benchmark_gallery.py
