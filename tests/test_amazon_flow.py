import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page
        browser.close()

def test_amazon_login(browser):
    login_page = LoginPage(browser)
    login_page.navigate("https://www.amazon.in/")
    login_page.go_to_login()
    login_page.login()
    # Optional: take screenshot after login
    login_page.screenshot("amazon_home_after_login")