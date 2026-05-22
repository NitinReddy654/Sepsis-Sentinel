PYTHON ?= python
PIP ?= $(PYTHON) -m pip

.PHONY: setup-basic setup-dashboard setup-full test-core test dashboard api lint format clean

setup-basic:
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements-basic.txt

setup-dashboard:
	$(PIP) install --upgrade pip
	$(PIP) install -r deploy/dashboard/requirements.txt

setup-full:
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

test-core:
	pytest tests/unit/test_fusion_head.py tests/unit/test_tft_encoder.py -q

test:
	pytest tests/ -q

dashboard:
	$(PYTHON) deploy/dashboard/app.py

api:
	$(PYTHON) cli.py serve --model-path deploy/triton/models/sepsis_sentinel/1/model.onnx --host 127.0.0.1 --port 8000

lint:
	$(PYTHON) -m compileall cli.py models training data_pipeline deploy explain tests

format:
	black .
	isort .

clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
