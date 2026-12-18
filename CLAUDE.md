# Automation Exercise Test Framework

## Project
Test automation for https://automationexercise.com
- UI tests: Python + pytest + Playwright, Page Object Model (POM)
- API tests: Python + pytest + requests

## Structure
- pages/            Page classes, one per page; all inherit BasePage
- tests/ui/         Browser tests; use page classes only
- tests/api/        API tests; no browser
- tests/conftest.py Shared fixtures (block_ads skips non-browser tests)
- utils/config.py   URLs and credentials (read from .env / GitHub Secrets)

## Commands
- Install:        pip install -r requirements.txt && playwright install
- All tests:      pytest
- UI only:        pytest -m ui
- API only:       pytest -m api
- Smoke only:     pytest -m smoke
- Watch browser:  pytest -m ui --headed

## Rules
- POM: no locators in test files; no asserts in page classes
- Locators: prefer [data-qa='...'] or ids over long CSS paths
- Page actions are named after user actions: login(), search(), add_product_to_cart()
- An action that leads to another page returns that page object
- API: GET uses params=, POST/PUT/DELETE use data=
- API responses: parse with json.loads(response.text) and assert on
  responseCode (the site always returns HTTP 200)
- Never hard-code passwords; import them from utils/config.py
- Tests must be independent: create the data they need, clean up after
- Mark tests: @pytest.mark.ui / api / smoke
