# DevSecOps Demo

A small FastAPI service for demonstrating a practical GitHub Actions Secure SDLC pipeline. This is an isolated demo project; do not add production credentials or real customer data.

## Local development

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
pytest
ruff check app tests
ruff format --check app tests
uvicorn app.main:app --reload
```

The API is available at `http://127.0.0.1:8000`; OpenAPI docs are at `/docs`.

## Local pre-commit

Install `pre-commit`, then run:

```bash
pre-commit install
pre-commit run --all-files
```

CI repeats the important checks because local hooks can be skipped.

## Pipeline overview

`.github/workflows/ci.yml` runs lint and unit tests, Gitleaks history scanning, Semgrep SAST, Trivy dependency/filesystem scan and CycloneDX SBOM generation, Checkov Dockerfile checks, and Docker image build plus Trivy image scan. The optional OWASP ZAP Baseline DAST job runs manually via `workflow_dispatch`.

On pushes to `main` and version tags, the workflow saves the built image as a short-lived artifact and publishes its commit-SHA tag to GitHub Container Registry (GHCR) in a separate job. Pull requests run the checks and build/scan the image without publishing it. Test and scanner reports, including the image SBOM, are uploaded as workflow artifacts. The manually triggered ZAP job scans a disposable instance of the demo app and uploads an HTML report.


## Scope and next steps

This starter is intentionally the first increment, not a complete security program. Next increments should add API-focused ZAP coverage, authenticated scanning only against controlled test accounts, Kubernetes/Terraform fixtures, CI policy and threat-model documentation, and an optional DefectDojo ingestion path. No scan targets outside this repository's disposable demo app.