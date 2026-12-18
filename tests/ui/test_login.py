import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from utils.config import TEST_EMAIL, TEST_PASSWORD


@pytest.mark.ui
@pytest.mark.smoke
def test_login_with_valid_credentials(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(TEST_EMAIL, TEST_PASSWORD)
    expect(login_page.logged_in_as).to_be_visible()


@pytest.mark.ui
def test_login_with_invalid_credentials(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("no_such_user_987@example.com", "wrongpass")
    expect(login_page.error_message).to_be_visible()


@pytest.mark.ui
def test_logout(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(TEST_EMAIL, TEST_PASSWORD)
    login_page.logout()
    expect(login_page.login_button).to_be_visible()  # back on the login form
