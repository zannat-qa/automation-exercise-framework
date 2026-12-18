# Automation Exercise – Test Automation Framework

![Tests](https://github.com/zannat-qa/automation-exercise-framework/actions/workflows/tests.yml/badge.svg)

Automated UI and API tests for [automationexercise.com](https://automationexercise.com).

## Tech stack
Python · pytest · Playwright · requests · pytest-html · GitHub Actions

## Design
- **Page Object Model** for UI tests (`pages/`)
- **API tests** for all 14 endpoints on the site's API list (`tests/api/`)
- Credentials kept out of code (`.env` locally, GitHub Secrets in CI)
- HTML report and log file in `reports/`

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
playwright install
copy .env.example .env          # then fill in a test account
```

## Run
```bash
pytest                  # everything
pytest -m smoke         # quick checks
pytest -m api           # API tests only
pytest -m ui --headed   # UI tests, watching the browser
```

## CI/CD
Every push and pull request to `main` runs the full suite on GitHub Actions.
The HTML report is attached to each run under **Artifacts**.
