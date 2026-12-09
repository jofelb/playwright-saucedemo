"""Shared test data and fixtures.

The accounts below are the public demo accounts shown on https://www.saucedemo.com.
"""
import os

import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")
STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"

expect.set_options(timeout=10_000)


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    login = LoginPage(page)
    login.open()
    return login


@pytest.fixture
def inventory(login_page: LoginPage, page: Page) -> InventoryPage:
    """Signed in as standard_user, on the Products page."""
    login_page.login(STANDARD_USER, PASSWORD)
    inv = InventoryPage(page)
    expect(inv.title).to_have_text("Products")
    return inv
