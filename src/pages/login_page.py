from src.locators import Locators
from src.pages.base_page import BasePage


class LoginPage(BasePage):

    def authorize(self, driver, email, password):
        self.click_element(Locators.MAIN_PERSONAL_ACCOUNT_BUTTON)
        self.login(email, password)


    def go_to_forgot_password(self):
        self.click_element(Locators.LOGIN_FORGOT_PASSWORD_LINK)


    def login(self, email, password):
        self.enter_text(Locators.LOGIN_EMAIL_INPUT, email)
        self.enter_text(Locators.LOGIN_PASSWORD_INPUT, password)
        self.click_element(Locators.LOGIN_SUBMIT_BUTTON)
