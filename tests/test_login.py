"""Sign-in and sign-out.

TC-LOGIN-01  valid user signs in and lands on Products
TC-LOGIN-02  invalid sign-ins show the right error (parametrized)
TC-LOGIN-03  user signs out and returns to the sign-in page
TC-LOGIN-04  Products page cannot be opened without signing in
"""
import re

import pytest
from playwright.sync_api import Page, expect

from conftest import LOCKED_OUT_USER, PASSWORD, STANDARD_USER


@pytest.mark.smoke
def test_valid_login(login_page, page: Page):
    login_page.login(STANDARD_USER, PASSWORD)
    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(page.locator('[data-test="title"]')).to_have_text("Products")


@pytest.mark.parametrize(
    "username, password, message",
    [
        (LOCKED_OUT_USER, PASSWORD, "Sorry, this user has been locked out."),
        (STANDARD_USER, "wrong_password", "Username and password do not match any user in this service"),
        ("unknown_user", PASSWORD, "Username and password do not match any user in this service"),
        ("", PASSWORD, "Username is required"),
        (STANDARD_USER, "", "Password is required"),
    ],
    ids=["locked-out", "wrong-password", "unknown-user", "empty-username", "empty-password"],
)
def test_invalid_login_shows_error(login_page, page: Page, username, password, message):
    login_page.login(username, password)
    expect(login_page.error).to_contain_text(message)
    expect(page).not_to_have_url(re.compile(r"/inventory\.html$"))


def test_logout(inventory, page: Page):
    inventory.logout()
    expect(page.locator('[data-test="login-button"]')).to_be_visible()


def test_inventory_requires_login(page: Page):
    page.goto("/inventory.html")
    expect(page.locator('[data-test="error"]')).to_contain_text("when you are logged in")
