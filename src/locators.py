from selenium.webdriver.common.by import By

# Локаторы для элементов интерфейса
class Locators:
    # Основная страница
    MAIN_CONSTRUCTOR_BASKET = (By.XPATH, "//div[contains(@class, 'constructor-element_pos_top')]")
    MAIN_CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    MAIN_CONSTRUCTOR_ORDER_BTN = (By.XPATH, "//button[text()='Оформить заказ']")
    MAIN_CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")
    MAIN_INGREDIENTS = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient__')]")
    MAIN_MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close_modified')]")
    MAIN_MODAL_INGREDIENT_TITLE = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title_modified')]")
    MAIN_ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    MAIN_PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")

    # Страница авторизации
    LOGIN_EMAIL_INPUT = (By.XPATH, "//input[(@type='text') and (@name='name')]")
    LOGIN_FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")
    LOGIN_PASSWORD_INPUT = (By.XPATH, "//input[(@type='password') and (@name='Пароль')]")
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']")
    LOGIN_TITLE = (By.XPATH, "//h2[text()='Вход']")

    # Страница восстановления пароля
    FORGOT_PASSWORD_CODE_INPUT = (By.XPATH, "//div[contains(@class, 'input_type_text')]")
    FORGOT_PASSWORD_EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    FORGOT_PASSWORD_INPUT = (By.XPATH, "//div[contains(@class, 'input pr-6 pl-6 input_type')]")
    FORGOT_PASSWORD_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    FORGOT_PASSWORD_TITLE = (By.XPATH, "//h2[text()='Восстановление пароля']")
    FORGOT_PASSWORD_TOGGLE_VISIBILITY_BUTTON = (By.XPATH, "//div[@class='input__icon input__icon-action']")

    # Личный кабинет
    PERSONAL_ACCOUNT_LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    PERSONAL_ACCOUNT_TITLE = (By.XPATH, "//a[text()='Профиль']")
    PERSONAL_ACCOUNT_ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")

    # Лента и карточки заказов и др.
    ORDER_CARD_RECEIPT = (By.XPATH, "//p[text()='Cостав']")
    ORDER_DETAILS_ID = (By.XPATH, "//h2[contains(@class, 'text_type_digits-large')]")
    ORDER_FEED_COMPLETED_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    ORDER_FEED_IN_PROGRESS_LIST = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__')]")
    ORDER_FEED_LIST = (By.XPATH, "//ul[contains(@class, 'OrderFeed_list__')]")
    ORDER_FEED_ORDER_CARD = (By.XPATH, "//li[contains(@class, 'OrderHistory_listItem__')]")
    ORDER_FEED_TOTAL_COMPLETED = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    ORDER_HISTORY_ID = (By.XPATH, "//div[contains(@class, 'OrderHistory_textBox__')]/p[@class='text text_type_digits-default']")
