# DevSecOps Demo

A small FastAPI service for demonstrating a practical, GitLab-first Secure SDLC pipeline. This is an isolated demo project; do not add production credentials or real customer data.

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

`.gitlab-ci.yml` runs lint and unit tests, Gitleaks history/worktree detection, Semgrep SAST, Trivy dependency/filesystem scan and CycloneDX SBOM generation, Checkov Dockerfile checks, and Docker image build plus Trivy image scan. DAST is temporarily disabled to keep the initial pipeline fast; it can be added later as a separate, controlled OWASP ZAP job against this demo application.

The image build uses Docker-in-Docker and therefore requires a Linux GitLab Runner configured to permit it. `build_image` always builds the image and saves `image.tar` as a short-lived artifact for scanning. `publish_image` loads that artifact, authenticates with GitLab's predefined CI registry credentials, and pushes the commit-SHA tag; it is created only on the default branch. Publishing happens in the package stage before the later container scan, so a failing scan does not remove the already-pushed tag. This ordering is intentional for the current demo and can be tightened when the security-gate policy is designed. This setup still requires a runner that supports Docker-in-Docker. Scanner JSON and test reports are retained as CI artifacts. GitLab's built-in vulnerability dashboard/report presentation can depend on subscription tier; the scanners themselves run as regular CI jobs.

## Scope and next steps

This starter is intentionally the first increment, not a complete security program. Next increments should add API-focused ZAP coverage, authenticated scanning only against controlled test accounts, Kubernetes/Terraform fixtures, CI policy and threat-model documentation, and an optional DefectDojo ingestion path. No scan targets outside this repository's disposable demo app.