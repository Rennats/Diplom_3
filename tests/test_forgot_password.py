import allure

from src.helpers import get_email, get_signup_data
from src.pages.main_page import MainPage
from src.pages.login_page import LoginPage
from src.pages.forgot_password_page import ForgotPasswordPage


@allure.feature("Восстановление пароля")
class TestForgotPassword:

    @allure.title("Переход на страницу восстановления пароля по кнопке «Восстановить пароль»")
    def test_navigate_to_forgot_password_page(self, driver):
        with allure.step("Переход к авторизации в личный кабинет"):
            main_page = MainPage(driver)
            main_page.go_to_login()

        with allure.step("Переход к восстановлению пароля"):
            login_page = LoginPage(driver)
            login_page.go_to_forgot_password()

            with allure.step(f"Проверка перехода на страницу восстановления пароля"):
                assert "forgot-password" in driver.current_url, \
                    f"Ожидался переход на страницу восстановления пароля. Текущий адрес: {driver.current_url}"


    @allure.title("Ввод почты и нажатие кнопки «Восстановить»")
    def test_submit_email_for_recovery(self, driver):
        with allure.step("Переход к авторизации в личный кабинет"):
            main_page = MainPage(driver)
            main_page.go_to_login()

        with allure.step("Переход к восстановлению пароля"):
            login_page = LoginPage(driver)
            login_page.go_to_forgot_password()

        email = get_email()

        with (allure.step(f"Запрос восстановления пароля для почты {email}")):
            forgot_page = ForgotPasswordPage(driver)
            forgot_page.enter_email(email)
            forgot_page.click_restore_button()

        with allure.step(f"Проверка отображения поля для ввода нового пароля"):
            assert forgot_page.is_password_field_displayed(), "Ожидалось отображение поля для ввода нового пароля"


    @allure.title("Клик по кнопке показать/скрыть пароль подсвечивает поле")
    def test_toggle_password_visible_highlights_field(self, driver):
        with allure.step("Переход в личный кабинет"):
            main_page = MainPage(driver)
            main_page.go_to_login()

        with allure.step("Переход к восстановлению пароля"):
            login_page = LoginPage(driver)
            login_page.go_to_forgot_password()

        email = get_email()

        with ((allure.step(f"Запрос восстановление пароля для почты {email}"))):
            forgot_page = ForgotPasswordPage(driver)
            forgot_page.enter_email(email)
            forgot_page.click_restore_button()

        with (allure.step(f"Клик по кнопке для показа пароля")):
            forgot_page.click_toggle_password()

        with allure.step(f"Проверка подсветки поля после клика по кнопке для показа пароля"):
            assert forgot_page.is_password_field_highlighted(), \
                "Ожидалось, что клик по кнопке показать пароль делает поле активным"

        with (allure.step(f"Клик по кнопке для скрытия пароля")):
            forgot_page.click_toggle_password()

        with allure.step(f"Проверка подсветки поля после клика по кнопке для скрытия пароля"):
            assert forgot_page.is_password_field_highlighted(), \
                "Ожидалось, что клик по кнопке скрыть пароль делает поле активным"
