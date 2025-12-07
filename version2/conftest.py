import pytest
from playwright.sync_api import sync_playwright


#to open the page 

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page
        browser.close()
        
@pytest.fixture
def logged_in_page(page):
    # Reusable login setup
    page.goto("https://buggy.justtestit.org/")
    page.locator('[placeholder="Login"]').fill("hsalma")
    page.locator('[name="password"]').fill("Salma@123")
    page.get_by_role("button", name="Login").click()
    return page
