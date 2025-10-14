from random import randrange
from src.helpers import drag_and_drop_by_script, Ingredients
from src.locators import Locators
from src.pages.base_page import BasePage
from src.pages.login_page import LoginPage


class MainPage(BasePage):

    def add_ingredient_to_basket(self, ingredient):
        # Формирование локатора по ID ингредиента
        ingredient_xpath = f"//a[@href='/ingredient/{ingredient["_id"]}']"
        ingredient_locator = ("xpath", ingredient_xpath)
        ingredient = self.find_element(ingredient_locator)
        basket = self.find_element(Locators.MAIN_CONSTRUCTOR_BASKET)

        # Drag'n'drop нужного ingredient в корзину на basket
        drag_and_drop_by_script(self.driver, ingredient, basket)
        # Возвращение сформированного xpath для проверок в тесте
        return ingredient_xpath


    def authorize(self, driver, email, password):
        self.go_to_login()
        login_page = LoginPage(driver)
        login_page.login(email, password)


    def click_ingredient(self, index = 0):
        ingredients = self.find_elements(Locators.MAIN_INGREDIENTS)
        self.click_on_provided_element(ingredients[index])


    def close_modal(self):
        # Клик по крестику
        self.click_element(Locators.MAIN_MODAL_CLOSE_BUTTON)


    def get_ingredient_counter(self, ing_xpath):
        ingredient_locator = ("xpath", ing_xpath)
        ingredient = self.find_element(ingredient_locator)
        return int(ingredient.text)


    def get_number_of_ingredients(self):
        return len(self.driver.find_elements(*Locators.MAIN_INGREDIENTS))


    def go_to_constructor(self):
        self.click_element(Locators.MAIN_CONSTRUCTOR_BUTTON)


    def go_to_login(self):
        self.click_element(Locators.MAIN_PERSONAL_ACCOUNT_BUTTON)


    def go_to_orders_feed(self):
        # Поиск элемента на покидаемой странице
        element = self.find_element(Locators.MAIN_CONSTRUCTOR_TITLE)
        # Переход по клику на новую страницу
        self.click_element(Locators.MAIN_ORDER_FEED_BUTTON)
        # Ожидание исчезновения элемента на покидаемой странице
        self.wait_for_stale(element)


    def go_to_orders_feed_from_account(self):
        # Поиск элемента на покидаемой странице
        element = self.find_element(Locators.PERSONAL_ACCOUNT_TITLE)
        # Переход по клику на новую страницу
        self.click_element(Locators.MAIN_ORDER_FEED_BUTTON)
        # Ожидание исчезновения элемента на покидаемой странице
        self.wait_for_stale(element)


    def go_to_personal_account(self):
        # Поиск элемента на покидаемой странице
        element = self.find_element(Locators.MAIN_CONSTRUCTOR_TITLE)
        # Переход по клику на новую страницу
        self.click_element(Locators.MAIN_PERSONAL_ACCOUNT_BUTTON)
        # Ожидание исчезновения элемента на покидаемой странице
        self.wait_for_stale(element)


    def is_modal_displayed(self):
        return self.element_is_displayed(Locators.MAIN_MODAL_INGREDIENT_TITLE)


    def place_new_order(self, sauces_count=1, fillings_count=1):
        # Допуская возможность изменения списка доступных ингредиентов, например,  из-за их отсутствия -
        # загружаю при каждом заказе

        ingredients = Ingredients()
        ingredients.load_ingredients()

        self.go_to_constructor()
        # Ожидание прорисовки списка ингредиентов
        self.wait_until_ingredients_displayed()

        # Добавление в корзину булок и ингредиентов согласно указанному кол-ву
        bun = ingredients.get_buns()[randrange(ingredients.get_buns_number())]
        self.add_ingredient_to_basket(bun)

        for count in range(sauces_count):
            sauce = ingredients.get_sauces()[randrange(ingredients.get_sauces_number())]
            self.add_ingredient_to_basket(sauce)

        for count in range(fillings_count):
            filling = ingredients.get_fillings()[randrange(ingredients.get_fillings_number())]
            self.add_ingredient_to_basket(filling)

        # Размещение заказа
        self.click_element(Locators.MAIN_CONSTRUCTOR_ORDER_BTN)
        new_order_number = self.get_new_element_text_after_change(Locators.ORDER_DETAILS_ID)

        # Закрытие модального окна
        self.close_modal()

        return new_order_number


    def wait_until_ingredients_displayed(self):
        self.element_is_displayed(Locators.MAIN_INGREDIENTS)
