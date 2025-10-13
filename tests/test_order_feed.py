import allure

from src.pages.main_page import MainPage
from src.pages.order_feed_page import OrderFeedPage
from src.pages.personal_account_page import PersonalAccountPage


@allure.feature("Раздел «Лента заказов»")
class TestOrderFeed:

    @allure.title("Если кликнуть на заказ, откроется всплывающее окно с деталями")
    def test_click_order_opens_modal(self, driver):
        main_page = MainPage(driver)

        with allure.step("Переход в ленту заказов"):
            main_page.go_to_orders_feed()

        with allure.step("Клик по карточке случайного заказа"):
            order_feed = OrderFeedPage(driver)
            # Ожидаем прорисовки ленты заказов
            order_feed.wait_until_feed_displayed()
            # Кликаем по случайной карточке заказа
            order_feed.click_random_order_card()

        with allure.step(f"Проверка открытия модального окна заказа"):
            assert order_feed.order_card_is_displayed() is True, f"Ожидалось открытие модального окна заказа"


    @allure.title("Заказы пользователя из раздела «История заказов» отображаются на странице «Лента заказов»")
    def test_user_order_appear_in_feed(self, driver, api_user):
        max_orders = 2

        with allure.step(f"Авторизация в сервисе с логином '{api_user["email"]}' и паролем '{api_user["password"]}'"):
            main_page = MainPage(driver)
            main_page.authorize(driver, api_user["email"], api_user["password"])

        with allure.step(f"Создание {max_orders} заказов пользователя"):
            for i in range(max_orders):
                main_page.place_new_order(1,2)

        # Поиск созданных заказов в истории заказов пользователя
        with allure.step("Переход в личный кабинет"):
            main_page.go_to_personal_account()

        with allure.step("Переход в историю заказов"):
            personal_page = PersonalAccountPage(driver)
            personal_page.go_to_order_history()

        with allure.step("Получение списка номеров заказов"):
            orders_numbers = personal_page.get_user_orders_history(max_orders)

        with allure.step(f"Проверка непустого списка заказов"):
            assert len(orders_numbers) > 0, "Ожидался непустой список заказов"

        with allure.step("Переход в Ленту заказов"):
            main_page.go_to_orders_feed_from_account()

        # Поиск созданных заказов в ленте заказов (в ней отображается 50 последних заказов)
        with allure.step(f"Поиск полученных в ЛК номеров заказов пользователя: {orders_numbers}"):
            order_feed = OrderFeedPage(driver)
            for num in orders_numbers:
                assert order_feed.check_order_number_in_history(num) is True, \
                    f"Ожидалось присутствие заказа {num} в ленте заказов"


    @allure.title("Счётчик 'Выполнено за всё время' увеличивается")
    def test_total_completed_counter_increases(self, driver, api_user):
        with allure.step(f"Авторизация в сервисе с логином '{api_user["email"]}' и паролем '{api_user["password"]}'"):
            main_page = MainPage(driver)
            main_page.authorize(driver, api_user["email"], api_user["password"])

        with allure.step("Переход в Ленту заказов"):
            main_page.go_to_orders_feed()

        order_feed = OrderFeedPage(driver)
        total_before = order_feed.get_total_completed()

        with allure.step("Создание нового заказа"):
            main_page.place_new_order(1,2)

        with allure.step("Возврат в Ленту заказов"):
            main_page.go_to_orders_feed()

        total_after = order_feed.get_total_completed()

        with allure.step(f"Проверка увеличения числа выполненных за всё время заказов: "
                         f"было {total_before}, стало {total_after}"):
            assert total_after > total_before, f"Ожидалось увеличение выполненных за всё время заказов"


    @allure.title("Счётчик 'Выполнено за сегодня' увеличивается")
    def test_completed_today_counter_increases(self, driver, api_user):
        with allure.step(f"Авторизация в сервисе с логином '{api_user["email"]}' и паролем '{api_user["password"]}'"):
            main_page = MainPage(driver)
            main_page.authorize(driver, api_user["email"], api_user["password"])

        order_feed = OrderFeedPage(driver)
        with allure.step("Переход в Ленту заказов"):
            main_page.go_to_orders_feed()
        today_before = order_feed.get_completed_today()

        with allure.step("Создание нового заказа"):
            main_page.place_new_order(1,3)

        with allure.step("Возврат в Ленту заказов"):
            main_page.go_to_orders_feed()

        today_after = order_feed.get_completed_today()

        with allure.step(f"Проверка увеличения числа выполненных за сегодня заказов: "
                         f"было {today_before}, стало {today_after}"):
            assert today_after > today_before, f"Ожидалось увеличение выполненных за сегодня заказов"


    @allure.title("Номер заказа появляется в разделе 'В работе'")
    def test_order_number_in_progress(self, driver, api_user):
        max_orders = 2

        with (allure.step(f"Авторизация в сервисе с логином '{api_user["email"]}' и паролем '{api_user["password"]}'")):
            main_page = MainPage(driver)
            main_page.authorize(driver, api_user["email"], api_user["password"])
            # main_page.authorize(driver, "g0stanner@gmail.com", "Qazse123")

        order_feed = OrderFeedPage(driver)
        with allure.step("Переход в Ленту заказов"):
            main_page.go_to_orders_feed()

        with allure.step("Создание нового заказа"):
            number = main_page.place_new_order(2,4)

        with allure.step("Возврат в Ленту заказов"):
            main_page.go_to_orders_feed()

        with allure.step(f"Проверка появление созданного заказа {number} в списке заказов 'В работе'"):
            # Так как при одновременной работе периодически возникают первыми чужие заказы, проверяем max_orders заказов
            appear = False
            for i in range(max_orders):
                appear = appear or (number in order_feed.get_in_proceed_orders_text())
            assert appear is True, \
                f"Ожидалось появление созданного заказа {number} в списке заказов 'В работе'"
