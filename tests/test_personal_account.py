import allure
from src.pages.main_page import MainPage
from src.pages.personal_account_page import PersonalAccountPage


@allure.feature("Личный кабинет")
class TestPersonalAccount:

    @allure.title("Переход по клику на «Личный кабинет»")
    def test_navigate_to_personal_account(self, driver, api_user):
        main_page = MainPage(driver)

        with allure.step(f"Авторизация в сервисе с логином '{api_user["email"]}' и паролем '{api_user["password"]}'"):
            main_page.authorize(driver, api_user["email"], api_user["password"])

        # После авторизации открывается главная страница - переходим в ЛК
        with allure.step("Переход в личный кабинет"):
            main_page.go_to_personal_account()

        assert "account" in driver.current_url, \
            f"Ожидался переход в личный кабинет. Текущий адрес: {driver.current_url}"


    @allure.title("Переход в раздел «История заказов»")
    def test_navigate_to_order_history(self, driver, api_user):
        main_page = MainPage(driver)

        # Авторизация с переданными данными пользователя
        with allure.step(f"Авторизация в сервисе с логином '{api_user["email"]}' и паролем '{api_user["password"]}'"):
            main_page.authorize(driver, api_user["email"], api_user["password"])

        # После авторизации открывается главная страница - переходим в ЛК
        with allure.step("Переход в личный кабинет"):
            main_page.go_to_personal_account()

        with allure.step("Переход в историю заказов"):
            personal_page = PersonalAccountPage(driver)
            personal_page.go_to_order_history()

        assert "order-history" in driver.current_url, \
            f"Ожидался переход в историю заказов. Текущий адрес: {driver.current_url}"


    @allure.title("Выход из аккаунта")
    def test_logout_from_account(self, driver, api_user):
        main_page = MainPage(driver)

        # Авторизация с переданными данными пользователя
        with allure.step(f"Авторизация в сервисе с логином '{api_user["email"]}' и паролем '{api_user["password"]}'"):
            main_page.authorize(driver, api_user["email"], api_user["password"])

        # После авторизации открывается главная страница - переходим в ЛК
        with allure.step("Переход в личный кабинет"):
            main_page.go_to_personal_account()

        with allure.step("Выход из аккаунта"):
            personal_page = PersonalAccountPage(driver)
            personal_page.click_logout()

        assert "login" in driver.current_url, \
            f"Ожидался выход из аккаунта и переход на страницу авторизации. Текущий адрес: {driver.current_url}"
