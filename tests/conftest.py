"""Shared pytest fixtures. pytest loads this file automatically."""
import re

import pytest

# Web addresses that belong to Google's ad services
AD_PATTERN = re.compile(
    r"googlesyndication|doubleclick|googleadservices|adservice\.google|fundingchoices"
)


@pytest.fixture(autouse=True)
def block_ads(request):
    """Runs before every test. Blocks pop-up ads in UI tests.
    Skipped for tests that don't use a browser (API tests)."""
    if "page" in request.fixturenames:
        page = request.getfixturevalue("page")
        page.route(AD_PATTERN, lambda route: route.abort())
    yield
