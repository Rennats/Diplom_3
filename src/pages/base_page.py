import allure
from src.config import Config
from src.helpers import click_on_element_by_script
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.TIMEOUT)


    def click_on_provided_element(self, element):
        with allure.step(f"Нажатие элемента '{element.text}'"):
            click_on_element_by_script(self.driver, element)


    def click_element(self, locator):
        with allure.step(f"Нажатие элемента \"{locator}\""):
            click_on_element_by_script(self.driver, self.wait.until(EC.element_to_be_clickable(locator)))


    def element_is_displayed(self, locator):
        with allure.step(f"Проверка видимости элемента с локатором \"{locator}\""):
            return self.find_element(locator).is_displayed()


    def element_is_present(self, locator):
        with allure.step(f"Проверка наличия элемента с локатором \"{locator}\""):
            try:
                return self.wait.until(EC.presence_of_element_located(locator)).is_displayed()
            except StaleElementReferenceException:
                return False


    def enter_text(self, locator, text):
        with allure.step(f"Ввод текста '{text}' в поле с локатором \"{locator}\""):
            self.find_element(locator).send_keys(text)


    def find_element(self, locator):
        with allure.step(f"Поиск элемента с локатором \"{locator}\""):
            try:
                element = self.wait.until(EC.visibility_of_element_located(locator))
                return element
            except TimeoutException:
                print(f"/nЭлемент с локатором \"{locator}\" не найден за {Config.TIMEOUT} секунд.")
                return None


    def find_elements(self, locator):
        with allure.step(f"Поиск элементов с локатором \"{locator}\""):
            try:
                elements = self.driver.find_elements(*locator)
                return elements
            except TimeoutException:
                print(f"/nЭлементы с локатором \"{locator}\" не найдены за {Config.TIMEOUT} секунд.")
                return None


    def get_text(self, locator):
        with allure.step(f"Получение текста элемента с локатором \"{locator}\""):
            return self.find_element(locator).text


    def wait_for_stale(self, element):
        with allure.step(f"Ожидание исчезновения элемента \"{element}\""):
            try:
                self.wait.until(EC.staleness_of(element))
            except TimeoutException:
                print(f"/nЭлемент не исчез за {Config.TIMEOUT} секунд.")


    def get_new_element_text_after_change(self, locator):
        def text_has_changed(element, initial_text):
            def _predicate(driver):
                    try:
                        return element.text != initial_text
                    except:
                        return False
            return _predicate

        element = self.find_element(locator)
        initial_text = element.text

        # Иногда здесь появляется номер чужого заказа
        with allure.step(f"Ожидание изменения начального текста '{initial_text}' элемента с локатором \"{locator}\""):
            try:
                self.wait.until(text_has_changed(element, initial_text))
            except TimeoutException:
                print(f"/nТекст элемента с локатором \"{locator}\" не изменился за {Config.TIMEOUT} секунд.")
        return element.text
