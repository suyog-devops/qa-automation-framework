import pytest
from playwright.sync_api import Page, expect

BASE_URL = "http://127.0.0.1:8000"

@pytest.mark.smoke
@pytest.mark.e2e
def test_homepage_title(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title("FinLedger Portal")

@pytest.mark.e2e
def test_dashboard_heading(page: Page):
    page.goto(BASE_URL)
    expect(page.locator("h1")).to_have_text("FinLedger Dashboard")

@pytest.mark.e2e
def test_submit_transaction(page: Page):
    page.goto(BASE_URL)
    page.fill("#amount", "250")
    page.click("#submit-btn")
    expect(page.locator("#status")).to_have_text("Submitted")

@pytest.mark.e2e
def test_initial_status_text(page: Page):
    page.goto(BASE_URL)
    expect(page.locator("#status")).to_have_text("Ready")
