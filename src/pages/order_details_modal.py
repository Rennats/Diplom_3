from src.locators import Locators
from src.pages.base_page import BasePage


class OrderDetailsModal(BasePage):
    def get_order_id(self):
        return self.get_text(Locators.ORDER_DETAILS_ID)
