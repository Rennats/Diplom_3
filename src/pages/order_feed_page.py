from random import randrange
from src.pages.base_page import BasePage
from src.locators import Locators


class OrderFeedPage(BasePage):

    def click_random_order_card(self):
        cards = self.find_elements(Locators.ORDER_FEED_ORDER_CARD)
        cards[randrange(len(cards))].click()


    def check_order_number_in_history(self, order_number):
        number_locator = ("xpath", f"//div[contains(@class, 'OrderHistory_textBox')]/p[text()='{order_number}']")
        return self.element_is_present(number_locator)


    def get_in_proceed_orders_text(self):
        return self.get_new_element_text_after_change(Locators.ORDER_FEED_IN_PROGRESS_LIST)


    def get_completed_today(self):
        return int(self.get_text(Locators.ORDER_FEED_COMPLETED_TODAY))


    def get_total_completed(self):
        return int(self.get_text(Locators.ORDER_FEED_TOTAL_COMPLETED))


    def order_card_is_displayed(self):
        return self.element_is_displayed(Locators.ORDER_CARD_RECEIPT)


    def wait_until_feed_displayed(self):
        self.element_is_displayed(Locators.ORDER_FEED_LIST)
