from src.locators import Locators
from src.pages.base_page import BasePage


class ForgotPasswordPage(BasePage):

    def enter_email(self, email):
        self.enter_text(Locators.FORGOT_PASSWORD_EMAIL_INPUT, email)


    def click_restore_button(self):
        self.click_element(Locators.FORGOT_PASSWORD_SUBMIT_BUTTON)
        self.find_element(Locators.FORGOT_PASSWORD_CODE_INPUT)


    def click_toggle_password(self):
        self.click_element(Locators.FORGOT_PASSWORD_TOGGLE_VISIBILITY_BUTTON)


    def is_password_field_displayed(self):
        return self.element_is_displayed(Locators.FORGOT_PASSWORD_INPUT)


    def is_password_field_highlighted(self):
        password_field = self.find_element(Locators.FORGOT_PASSWORD_INPUT)
        return "input_status_active" in password_field.get_attribute("class")
