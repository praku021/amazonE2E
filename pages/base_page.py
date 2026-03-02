import os

class BasePage:
    def __init__(self, page):
        self.page = page

    def click(self, locator):
        self.page.locator(locator).click(timeout=10000)

    def fill(self, locator, text):
        self.page.locator(locator).fill(text, timeout=10000)

    def navigate(self, url):
        self.page.goto(url, timeout=15000)

    def screenshot(self, name):
        os.makedirs("screenshots", exist_ok=True)
        self.page.screenshot(path=f"screenshots/{name}.png")