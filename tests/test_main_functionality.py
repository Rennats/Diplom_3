import allure

from random import randrange
from src.config import Config
from src.helpers import Ingredients
from src.pages.main_page import MainPage


@allure.feature("Проверка основного функционала")
class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_navigate_to_constructor(self, driver, api_user):
        main_page = MainPage(driver)

        with (allure.step("Переход на страницу авторизации")):
            main_page.go_to_login()

        with (allure.step("Переход в конструктор")):
            main_page.go_to_constructor()

        with allure.step(f"Проверка перехода в конструктор"):
            assert driver.current_url == Config.BASE_URL, \
                f"Ожидался переход в конструктор. Текущий адрес: {driver.current_url}"


    @allure.title("Переход по клику на «Лента заказов»")
    def test_navigate_to_order_feed(self, driver):
        main_page = MainPage(driver)

        with allure.step("Переход в ленту заказов"):
            main_page.go_to_orders_feed()

        with allure.step(f"Проверка перехода в ленту заказов"):
            assert "feed" in driver.current_url, \
                f"Ожидался переход в ленту заказов. Текущий адрес: {driver.current_url}"


    @allure.title("Если кликнуть на ингредиент, появится всплывающее окно с деталями")
    def test_ingredient_click_opens_modal(self, driver):
        main_page = MainPage(driver)

        # Ожидание прорисовки списка ингредиентов
        main_page.wait_until_ingredients_displayed()

        with allure.step("Открытие модального окна после клика по ингредиенту"):
            main_page.click_ingredient(randrange(main_page.get_number_of_ingredients()))

        with allure.step(f"Проверка открытия модального окна после клика по ингредиенту"):
            assert main_page.is_modal_displayed(), \
                f"Ожидалось открытие модального окна после клика по ингредиенту"


    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_ingredient_modal(self, driver):
        main_page = MainPage(driver)

        # Ожидание прорисовки списка ингредиентов
        main_page.wait_until_ingredients_displayed()

        with allure.step("Открытие модального окна после клика по ингредиенту"):
            main_page.click_ingredient(randrange(main_page.get_number_of_ingredients()))

        with allure.step("Закрытие модального окна кликом по крестику"):
            main_page.close_modal()

        with allure.step(f"Проверка закрытие модального окна ингредиента кликом по крестику"):
            assert not main_page.is_modal_displayed() is False, \
                f"Ожидалось закрытие модального окна ингредиента кликом по крестику"


    @allure.title("При добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента")
    def test_ingredient_counter_increases_after_adding_to_order(self, driver):
        ingredients = Ingredients()
        with allure.step("Загрузка списка ингредиентов"):
            ingredients.load_ingredients()

        main_page = MainPage(driver)
        # Ожидание прорисовки списка ингредиентов
        main_page.wait_until_ingredients_displayed()

        with allure.step("Выбор булки"):
            bun = ingredients.get_buns()[randrange(ingredients.get_buns_number())]
        with allure.step(f"Добавление 2 булок '{bun["name"]}' в корзину"):
            bun_xpath = main_page.add_ingredient_to_basket(bun)
            # Дополнение xpath ингредиента для доступа к каунтеру
            bun_xpath += '/div/p'
        with allure.step(f"Проверка каунтера булки '{bun["name"]}' после добавления в заказ"):
            assert main_page.get_ingredient_counter(bun_xpath) == 2

        with allure.step("Выбор соуса"):
            sauce = ingredients.get_sauces()[randrange(ingredients.get_sauces_number())]
        with allure.step(f"Добавление соуса '{sauce["name"]}' в корзину"):
            sauce_xpath = main_page.add_ingredient_to_basket(sauce)
            # Дополнение xpath ингредиента для доступа к каунтеру
            sauce_xpath += '/div/p'
        with allure.step(f"Проверка каунтера соуса '{sauce["name"]}' после добавления в заказ"):
            assert main_page.get_ingredient_counter(sauce_xpath) == 1

        with allure.step("Выбор начинки"):
            filling = ingredients.get_fillings()[randrange(ingredients.get_fillings_number())]
        with allure.step(f"Добавление 3 штук начинки '{filling["name"]}' в корзину"):
            main_page.add_ingredient_to_basket(filling)
            main_page.add_ingredient_to_basket(filling)
            filling_xpath = main_page.add_ingredient_to_basket(filling)
            # Дополнение xpath ингредиента для доступа к каунтеру
            filling_xpath += '/div/p'
        with allure.step(f"Проверка каунтера начинки '{filling["name"]}' после добавления в заказ"):
            assert main_page.get_ingredient_counter(filling_xpath) == 3


    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_authorized_user_can_place_order(self, driver, api_user):
        ingredients = Ingredients()
        with allure.step("Загрузка списка ингредиентов"):
            ingredients.load_ingredients()

        with allure.step(f"Авторизация в сервисе с логином '{api_user["email"]}' и паролем '{api_user["password"]}'"):
            main_page = MainPage(driver)
            main_page.authorize(driver, api_user["email"], api_user["password"])

        with allure.step(f"Создание нового заказа пользователя'"):
            order_number = main_page.place_new_order(1,2)

        with allure.step(f"Проверка появления модального окна с номером заказа {order_number} после его обработки"):
            assert order_number != "9999", \
                f"Ожидалось изменение номера заказа с первоначального значения 9999"
