# Contributing

Thanks for taking a look at Sepsis Sentinel. This project is structured as a research and engineering reference implementation, so contributions should keep the repository reproducible, privacy-aware, and easy to review.

## Local Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-basic.txt
```

For the full ML stack:

```bash
python -m pip install -r requirements.txt
```

## Development Commands

```bash
make test-core
make dashboard
make lint
```

If `make` is unavailable, use the equivalent commands documented in `README.md`.

## Pull Request Checklist

- Keep changes scoped to one clear concern.
- Add or update tests for behavior changes.
- Run `pytest tests/unit/test_fusion_head.py tests/unit/test_tft_encoder.py -q` before opening a PR.
- Run `black .` and `isort .` for Python formatting.
- Do not commit PHI, MIMIC-IV files, trained checkpoints derived from PHI, credentials, or local environment files.
- Update `README.md` when commands, setup steps, or architecture assumptions change.

## Data Policy

Only synthetic examples should live in this repository. Store raw clinical data, processed patient-level datasets, and trained artifacts outside Git or in an approved private artifact store.
