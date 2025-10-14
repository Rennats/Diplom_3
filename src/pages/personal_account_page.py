from src.pages.base_page import BasePage
from src.locators import Locators


class PersonalAccountPage(BasePage):

    def click_logout(self):
        # Поиск элемента на покидаемой странице
        element = self.find_element(Locators.PERSONAL_ACCOUNT_TITLE)
        # Переход по клику на новую страницу
        self.click_element(Locators.PERSONAL_ACCOUNT_LOGOUT_BUTTON)
        # Ожидание исчезновения элемента на покидаемой странице
        self.wait_for_stale(element)


    def go_to_order_history(self):
        self.click_element(Locators.PERSONAL_ACCOUNT_ORDER_HISTORY_LINK)


    def get_user_orders_history(self, number):
        orders_numbers = []
        # Ожидание появления number созданных заказов в истории заказов
        count = 0
        while count < number-1:
            orders = self.find_elements(Locators.ORDER_HISTORY_ID)
            count = len(orders)
        for order in orders:
            orders_numbers.append(order.text)
        return orders_numbers
