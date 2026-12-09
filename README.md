# Playwright + Pytest: Sauce Demo UI Tests

[![tests](https://github.com/<your-username>/playwright-saucedemo/actions/workflows/tests.yml/badge.svg)](https://github.com/<your-username>/playwright-saucedemo/actions/workflows/tests.yml)

Automated UI tests for [Sauce Demo](https://www.saucedemo.com), a public practice shop, written in **Python** with
**Playwright** and **Pytest**. The tests run in **Chromium, Firefox and WebKit** on every push and pull request
through **GitHub Actions**.

## What is tested

| Area | Test cases |
|---|---|
| **Login** (`tests/test_login.py`) | Valid sign-in · locked-out user · wrong password · unknown user · empty username · empty password · sign-out · Products page blocked without sign-in |
| **Products** (`tests/test_inventory.py`) | 6 products listed · sort by name A–Z / Z–A · sort by price low–high / high–low · add to cart updates badge · remove updates badge |
| **Cart & checkout** (`tests/test_checkout.py`) | Cart shows added items · remove from cart · full checkout · subtotal equals sum of prices · missing first name / last name / postal code |

**22 test cases per browser, 66 in total**, covering positive and negative paths.

## Project structure

```
playwright-saucedemo/
├── pages/                  Page Object Model: one class per page
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/                  test files, grouped by feature
├── conftest.py             shared fixtures (signed-in session) and test data
├── pytest.ini              base URL, screenshots on failure
└── .github/workflows/      CI: runs every browser in parallel
```

**Design choices**

- **Page Object Model.** Locators and page actions live in `pages/`, so a UI change is fixed in one place.
- **Stable locators.** Elements are found by `data-test` attributes and roles, not by CSS classes or layout.
- **Fixtures for setup.** `inventory` signs in once per test; `cart` builds on it and adds two items.
- **Parametrized tests.** One test function covers many negative cases (`pytest.mark.parametrize`).
- **Web-first assertions.** Playwright's `expect` waits for the page, so there are no fixed `sleep` calls.
- **Evidence on failure.** A screenshot is saved for every failed test and uploaded as a CI artifact.

## Run it locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium firefox webkit

pytest                                   # Chromium, headless
pytest --browser firefox --browser webkit
pytest --headed --slowmo 500             # watch the browser
pytest -m smoke                          # quick happy-path checks only
```

Screenshots of failed tests are saved in `test-results/`.

## Tools

Python · Pytest · Playwright · pytest-playwright · GitHub Actions
