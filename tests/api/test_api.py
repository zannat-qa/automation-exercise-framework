"""
API tests for https://automationexercise.com (API List, APIs 1-14).

Note: this site always returns HTTP 200 and puts the real status in the
JSON body as "responseCode". The body is also served as text/html, so we
parse it with json.loads(response.text) instead of response.json().
"""
import json
import time

import pytest
import requests

pytestmark = pytest.mark.api

from utils.config import API_URL as BASE_URL
TIMEOUT = 15


def parse(response):
    """Return the JSON body of an Automation Exercise response as a dict."""
    assert response.status_code == 200, f"HTTP {response.status_code}"
    return json.loads(response.text)


# ---------------------------------------------------------------- fixtures
@pytest.fixture(scope="module")
def user():
    """Unique test user data (new email on every run)."""
    stamp = int(time.time())
    return {
        "name": "QA Tester",
        "email": f"qa_tester_{stamp}@example.com",
        "password": "Test@12345",
        "title": "Mr",
        "birth_date": "10",
        "birth_month": "May",
        "birth_year": "1995",
        "firstname": "QA",
        "lastname": "Tester",
        "company": "QA Quest",
        "address1": "123 Test Street",
        "address2": "Suite 1",
        "country": "United States",
        "zipcode": "70501",
        "state": "Louisiana",
        "city": "Lafayette",
        "mobile_number": "3375550100",
    }


@pytest.fixture(scope="module")
def registered_user(user):
    """Create the account once for the login/detail tests, delete it afterwards."""
    body = parse(requests.post(f"{BASE_URL}/createAccount", data=user, timeout=TIMEOUT))
    assert body["responseCode"] == 201, body
    yield user
    requests.delete(
        f"{BASE_URL}/deleteAccount",
        data={"email": user["email"], "password": user["password"]},
        timeout=TIMEOUT,
    )


# ------------------------------------------------------- products & brands
def test_01_get_all_products():
    body = parse(requests.get(f"{BASE_URL}/productsList", timeout=TIMEOUT))
    assert body["responseCode"] == 200
    assert len(body["products"]) > 0
    first = body["products"][0]
    for key in ("id", "name", "price", "brand", "category"):
        assert key in first


def test_02_post_to_products_list_not_supported():
    body = parse(requests.post(f"{BASE_URL}/productsList", timeout=TIMEOUT))
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."


def test_03_get_all_brands():
    body = parse(requests.get(f"{BASE_URL}/brandsList", timeout=TIMEOUT))
    assert body["responseCode"] == 200
    assert len(body["brands"]) > 0
    assert {"id", "brand"} <= body["brands"][0].keys()


def test_04_put_to_brands_list_not_supported():
    body = parse(requests.put(f"{BASE_URL}/brandsList", timeout=TIMEOUT))
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."


@pytest.mark.parametrize("term", ["top", "tshirt", "jean"])
def test_05_search_product(term):
    body = parse(
        requests.post(f"{BASE_URL}/searchProduct", data={"search_product": term}, timeout=TIMEOUT)
    )
    assert body["responseCode"] == 200
    assert len(body["products"]) > 0


def test_06_search_product_missing_parameter():
    body = parse(requests.post(f"{BASE_URL}/searchProduct", timeout=TIMEOUT))
    assert body["responseCode"] == 400
    assert body["message"] == "Bad request, search_product parameter is missing in POST request."


# ------------------------------------------------------------------ login
def test_07_verify_login_valid(registered_user):
    body = parse(
        requests.post(
            f"{BASE_URL}/verifyLogin",
            data={"email": registered_user["email"], "password": registered_user["password"]},
            timeout=TIMEOUT,
        )
    )
    assert body["responseCode"] == 200
    assert body["message"] == "User exists!"


def test_08_verify_login_missing_email():
    body = parse(
        requests.post(f"{BASE_URL}/verifyLogin", data={"password": "whatever"}, timeout=TIMEOUT)
    )
    assert body["responseCode"] == 400
    assert body["message"] == (
        "Bad request, email or password parameter is missing in POST request."
    )


def test_09_delete_to_verify_login_not_supported():
    body = parse(requests.delete(f"{BASE_URL}/verifyLogin", timeout=TIMEOUT))
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."


def test_10_verify_login_invalid_user():
    body = parse(
        requests.post(
            f"{BASE_URL}/verifyLogin",
            data={"email": "no_such_user_987@example.com", "password": "wrong"},
            timeout=TIMEOUT,
        )
    )
    assert body["responseCode"] == 404
    assert body["message"] == "User not found!"


# ------------------------------------------------------- account lifecycle
def test_11_to_14_account_lifecycle(user):
    """Create -> get details -> update -> delete, using a fresh account."""
    data = dict(user, email=f"lifecycle_{int(time.time())}@example.com")

    # API 11: create account
    body = parse(requests.post(f"{BASE_URL}/createAccount", data=data, timeout=TIMEOUT))
    assert body["responseCode"] == 201
    assert body["message"] == "User created!"

    try:
        # API 14: get user detail by email
        body = parse(
            requests.get(
                f"{BASE_URL}/getUserDetailByEmail", params={"email": data["email"]}, timeout=TIMEOUT
            )
        )
        assert body["responseCode"] == 200
        assert body["user"]["email"] == data["email"]
        assert body["user"]["name"] == data["name"]

        # API 13: update account
        updated = dict(data, city="New Orleans", company="QA Quest Updated")
        body = parse(requests.put(f"{BASE_URL}/updateAccount", data=updated, timeout=TIMEOUT))
        assert body["responseCode"] == 200
        assert body["message"] == "User updated!"

        body = parse(
            requests.get(
                f"{BASE_URL}/getUserDetailByEmail", params={"email": data["email"]}, timeout=TIMEOUT
            )
        )
        assert body["user"]["city"] == "New Orleans"
    finally:
        # API 12: delete account (runs even if a check above fails)
        body = parse(
            requests.delete(
                f"{BASE_URL}/deleteAccount",
                data={"email": data["email"], "password": data["password"]},
                timeout=TIMEOUT,
            )
        )
    assert body["responseCode"] == 200
    assert body["message"] == "Account deleted!"
