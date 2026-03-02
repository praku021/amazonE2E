from pages.base_page import BasePage
from pages.locators import AmazonLocators
from utils.config import EMAIL, PASSWORD

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    def go_to_login(self):
        self.click(AmazonLocators.SIGNIN_LINK)

    def login(self):
        self.fill(AmazonLocators.EMAIL_INPUT, EMAIL)
        self.click(AmazonLocators.CONTINUE_BUTTON)
        self.fill(AmazonLocators.PASSWORD_INPUT, PASSWORD)
        self.click(AmazonLocators.SIGNIN_BUTTON)