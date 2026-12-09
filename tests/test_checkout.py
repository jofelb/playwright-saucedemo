"""Cart and checkout.

TC-CHK-01  cart shows the items that were added
TC-CHK-02  removing an item in the cart takes it out
TC-CHK-03  full checkout completes with a thank-you message
TC-CHK-04  subtotal equals the sum of item prices
TC-CHK-05  missing checkout details show the right error (parametrized)
"""
import re

import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

ITEMS = ["Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt"]


@pytest.fixture
def cart(inventory, page: Page) -> CartPage:
    """Two items in the cart, on the cart page."""
    for name in ITEMS:
        inventory.add_to_cart(name)
    inventory.open_cart()
    return CartPage(page)


def test_cart_shows_added_items(cart):
    expect(cart.item_names).to_have_text(ITEMS)


def test_remove_item_in_cart(cart):
    cart.remove(ITEMS[0])
    expect(cart.item_names).to_have_text([ITEMS[1]])


@pytest.mark.smoke
def test_complete_checkout(cart, page: Page):
    cart.checkout()
    checkout = CheckoutPage(page)
    checkout.fill_information("Juan", "Dela Cruz", "1000")
    expect(page).to_have_url(re.compile(r"/checkout-step-two\.html$"))
    checkout.finish()
    expect(checkout.complete_header).to_have_text("Thank you for your order!")


def test_subtotal_matches_item_prices(cart, page: Page):
    cart.checkout()
    checkout = CheckoutPage(page)
    checkout.fill_information("Juan", "Dela Cruz", "1000")
    expect(checkout.item_prices).to_have_count(len(ITEMS))
    assert checkout.subtotal_value() == pytest.approx(sum(checkout.prices()))


@pytest.mark.parametrize(
    "first, last, postal, message",
    [
        ("", "Dela Cruz", "1000", "First Name is required"),
        ("Juan", "", "1000", "Last Name is required"),
        ("Juan", "Dela Cruz", "", "Postal Code is required"),
    ],
    ids=["no-first-name", "no-last-name", "no-postal-code"],
)
def test_checkout_requires_details(cart, page: Page, first, last, postal, message):
    cart.checkout()
    checkout = CheckoutPage(page)
    checkout.fill_information(first, last, postal)
    expect(checkout.error).to_contain_text(message)
