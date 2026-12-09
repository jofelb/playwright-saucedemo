"""Products page: listing, sorting and the cart badge.

TC-INV-01  six products are listed
TC-INV-02  sorting by name and price works (parametrized)
TC-INV-03  adding items updates the cart badge
TC-INV-04  removing an item updates the cart badge
"""
import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_products_are_listed(inventory):
    expect(inventory.items).to_have_count(6)


@pytest.mark.parametrize(
    "option, key, reverse",
    [("az", "names", False), ("za", "names", True), ("lohi", "prices", False), ("hilo", "prices", True)],
    ids=["name-a-z", "name-z-a", "price-low-high", "price-high-low"],
)
def test_sorting(inventory, option, key, reverse):
    inventory.sort_by(option)
    values = getattr(inventory, key)()
    assert values == sorted(values, reverse=reverse)


def test_add_to_cart_updates_badge(inventory):
    expect(inventory.cart_badge).to_have_count(0)
    inventory.add_to_cart("Sauce Labs Backpack")
    expect(inventory.cart_badge).to_have_text("1")
    inventory.add_to_cart("Sauce Labs Bike Light")
    expect(inventory.cart_badge).to_have_text("2")


def test_remove_from_cart_updates_badge(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")
    inventory.remove_from_cart("Sauce Labs Backpack")
    expect(inventory.cart_badge).to_have_text("1")
    inventory.remove_from_cart("Sauce Labs Bike Light")
    expect(inventory.cart_badge).to_have_count(0)
