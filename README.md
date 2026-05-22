# Sepsis Sentinel

End-to-end multimodal sepsis risk prediction system with PyTorch model components, MIMIC-IV ETL scaffolding, explainability utilities, a FastAPI inference layer, and a real-time Flask dashboard.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-2.x-orange)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688)
![License](https://img.shields.io/badge/license-MIT-green)

Sepsis Sentinel is a portfolio-grade reference implementation for early sepsis risk modeling. The system combines temporal clinical signals, patient-stay graph structure, and attention-based fusion to estimate patient-level sepsis risk and expose model outputs through operational interfaces.

This repository does not include PHI, MIMIC-IV data, trained checkpoints, or clinical deployment credentials. The included dashboard and `patient.json` are synthetic demo assets.

## Table Of Contents

- [Highlights](#highlights)
- [Architecture](#architecture)
- [Repository Layout](#repository-layout)
- [Quick Start](#quick-start)
- [Run The Dashboard Demo](#run-the-dashboard-demo)
- [Run The CLI Smoke Test](#run-the-cli-smoke-test)
- [Run Tests](#run-tests)
- [Training Workflow](#training-workflow)
- [Inference And Serving](#inference-and-serving)
- [Configuration](#configuration)
- [Data And Privacy](#data-and-privacy)
- [Project Timeline](#project-timeline)
- [Development Workflow](#development-workflow)
- [Roadmap](#roadmap)
- [License](#license)

## Highlights

- Multimodal modeling: Temporal Fusion Transformer encoder, heterogeneous graph neural network, and attention-based fusion head.
- Clinical time-series pipeline: 30-minute windows, 72-step context, configurable 6-hour prediction horizon.
- MIMIC-IV ETL scaffolding: PySpark schema configuration for vitals, labs, waveform features, and Sepsis-3 label construction.
- Explainability: SHAP and Integrated Gradients runners for local and global feature attribution workflows.
- Serving layer: FastAPI request validation, WebSocket streaming hooks, Triton inference integration scaffold.
- Real-time dashboard: Flask-SocketIO dashboard with synthetic patient streams, risk cards, alerting, Plotly charts, and patient drilldowns.
- Test coverage by design: unit and integration tests for model components and end-to-end data/model flow.

## Architecture

```mermaid
flowchart LR
    raw[MIMIC-IV EHR + waveform data] --> etl[PySpark ETL]
    etl --> curated[Curated time-series and graph tensors]
    curated --> tft[Temporal Fusion Transformer]
    curated --> gnn[Heterogeneous GNN]
    tft --> fusion[Attention Fusion Head]
    gnn --> fusion
    fusion --> risk[Sepsis risk prediction]
    risk --> api[FastAPI / Triton serving]
    risk --> explain[SHAP + Integrated Gradients]
    api --> dashboard[Real-time dashboard]
```

| Layer | Implementation | Purpose |
| --- | --- | --- |
| Data pipeline | `data_pipeline/` | Converts raw EHR/waveform tables into model-ready temporal and graph features. |
| Temporal encoder | `models/tft_encoder.py` | Learns longitudinal vitals/labs/waveform patterns across the prediction window. |
| Graph encoder | `models/hetero_gnn.py` | Models patient, stay, and day relationships with heterogeneous message passing. |
| Fusion head | `models/fusion_head.py` | Combines TFT and GNN embeddings with attention and focal loss. |
| Training | `training/` | PyTorch Lightning training loop, metrics, checkpointing, and config-driven experiments. |
| Explainability | `explain/` | Attribution workflows for feature importance and prediction interpretation. |
| Serving | `deploy/api/` | FastAPI inference API with request validation and WebSocket support. |
| Dashboard | `deploy/dashboard/` | Real-time operational UI using synthetic streaming data for local demonstration. |

## Repository Layout

```text
Sepsis-Sentinel/
├── cli.py                         # Unified train, predict, serve, export, and ETL CLI
├── configs/                       # Training and inference configuration
├── data_pipeline/                 # MIMIC-IV ETL and data module code
├── deploy/
│   ├── api/                       # FastAPI serving application
│   ├── dashboard/                 # Flask-SocketIO monitoring dashboard
│   ├── nginx/                     # Reverse proxy configuration
│   ├── triton/                    # Triton model configuration scaffold
│   └── docker-compose.yml         # Local service orchestration scaffold
├── explain/                       # SHAP and Integrated Gradients utilities
├── models/                        # TFT, GNN, fusion head, and ONNX export code
├── tests/                         # Unit and integration tests
├── training/                      # PyTorch Lightning training module
├── patient.json                   # Synthetic sample request for CLI smoke testing
├── requirements-basic.txt         # Lightweight dependencies for core local tests
├── requirements.txt               # Full research/deployment dependency set
└── environment.yml                # Conda environment for full ML workflow
```

## Quick Start

### Prerequisites

- Python 3.10 or 3.11 is recommended for the full ML stack.
- Git.
- Optional: Docker and NVIDIA GPU runtime for Triton-based serving.
- Optional: PhysioNet-approved MIMIC-IV access for real training data.

### Clone

```bash
git clone https://github.com/NitinReddy654/Sepsis-Sentinel.git
cd Sepsis-Sentinel
```

### Create A Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

On Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
```

## Run The Dashboard Demo

The dashboard demo does not require MIMIC-IV data or a trained checkpoint. It streams synthetic patient records so reviewers can inspect the operational UI immediately.

```bash
python -m pip install -r deploy/dashboard/requirements.txt
python deploy/dashboard/app.py
```

Open:

```text
http://127.0.0.1:5000
```

The dashboard includes:

- Live patient risk cards.
- Risk level stratification: low, medium, high, critical.
- Patient detail pages with vitals, labs, risk timeline, and SHAP-style contribution charts.
- WebSocket updates through Flask-SocketIO.

## Run The CLI Smoke Test

Install the lightweight dependency set:

```bash
python -m pip install -r requirements-basic.txt
```

View available commands:

```bash
python cli.py --help
```

Run a synthetic prediction smoke test:

```bash
python cli.py predict \
  --model-path model_artifacts/demo.onnx \
  --input-file patient.json \
  --explain
```

The current CLI prediction path returns a deterministic mock response so the command-line interface can be reviewed without a trained model artifact.

## Run Tests

Core unit tests:

```bash
python -m pip install -r requirements-basic.txt
pytest tests/unit/test_fusion_head.py tests/unit/test_tft_encoder.py -q
```

Full test suite:

```bash
python -m pip install -r requirements.txt
pytest tests/ -q
```

The full suite requires graph, Spark, and deployment dependencies. Use the core test command for a fast local smoke test, and the full command when validating the complete stack.

## Training Workflow

The training path expects processed clinical data. No real patient data is included in this repository.

### 1. Prepare MIMIC-IV Data

Place raw MIMIC-IV extracts outside the Git repository, for example:

```text
data/raw/mimic-iv/
├── ehr/
└── waveforms/
```

Run ETL:

```bash
python cli.py etl \
  --config data_pipeline/schema.yaml \
  --input-path data/raw/mimic-iv \
  --output-path data/processed
```

### 2. Train

```bash
python cli.py train \
  --config configs/train_tft_gnn.yaml \
  --data-path data/processed \
  --output-dir outputs
```

For a fast validation pass:

```bash
python cli.py train \
  --config configs/train_tft_gnn.yaml \
  --data-path data/processed \
  --output-dir outputs \
  --debug
```

### 3. Evaluate

```bash
python evaluate.py --help
```

Evaluation utilities are structured around AUROC, AUPRC, calibration, threshold analysis, and bias checks configured in `configs/train_tft_gnn.yaml`.

## Inference And Serving

### Local API

The FastAPI service is designed to call a Triton-hosted model. When running outside Docker Compose, expose Triton HTTP on `localhost:8001` or set `TRITON_URL` to the correct endpoint.

Start the API after a model is exported and available to Triton:

```bash
TRITON_URL=localhost:8001 python cli.py serve \
  --model-path deploy/triton/models/sepsis_sentinel/1/model.onnx \
  --host 127.0.0.1 \
  --port 8000
```

Health check:

```bash
curl http://127.0.0.1:8000/health
```

Interactive API docs:

```text
http://127.0.0.1:8000/docs
```

### Docker Compose

The compose file is a deployment scaffold for API, dashboard, Nginx, Redis, and Triton. It expects a Triton-compatible model repository before the API can return live model predictions.

```bash
cd deploy
docker compose up --build
```

Recommended Triton model layout:

```text
deploy/triton/models/
└── sepsis_sentinel/
    ├── config.pbtxt
    └── 1/
        └── model.onnx
```

## Configuration

Primary configuration files:

- `configs/train_tft_gnn.yaml`: model dimensions, optimizer, training loop, metrics, bias evaluation, and deployment export settings.
- `configs/infer.yaml`: inference, API, monitoring, explainability, clinical integration, and security settings.
- `data_pipeline/schema.yaml`: MIMIC-IV item mappings, Sepsis-3 labeling settings, preprocessing, and output paths.

## Data And Privacy

- Do not commit MIMIC-IV data, derived patient-level datasets, checkpoints trained on PHI, API keys, or local credentials.
- The repository intentionally tracks only synthetic sample data.
- `configs/infer.yaml` includes PHI masking fields such as `patient_id`, `mrn`, `name`, and `dob` for downstream deployment hardening.
- This project is not a medical device and is not clinically validated. It is for engineering demonstration and research workflow design.

## Project Timeline

- August-December 2023: Initial research, problem framing, prototype design, and architecture exploration.
- 2024-2025: Continued local development of model components, ETL scaffolding, dashboard workflows, and deployment structure.
- May 2026: Public repository cleanup, documentation pass, and GitHub release.

## Development Workflow

Install developer tools:

```bash
python -m pip install -r requirements-basic.txt
python -m pip install black isort pytest pytest-cov
```

Format and test:

```bash
black .
isort .
pytest tests/unit/test_fusion_head.py tests/unit/test_tft_encoder.py -q
```

Before pushing:

```bash
git status --short
git diff --check
```

## Roadmap

- Replace CLI mock prediction path with ONNX Runtime or Triton-backed inference.
- Add reproducible synthetic-data training fixtures for CI.
- Add model-card documentation with intended use, limitations, and fairness evaluation outputs.
- Add Prometheus/Grafana deployment assets after metrics are wired end to end.
- Add checkpoint export validation comparing PyTorch and ONNX outputs.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
