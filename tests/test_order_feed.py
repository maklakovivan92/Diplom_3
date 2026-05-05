import allure
from pages.main_page import MainPage
from conftest import *


class TestOrderFeed:

    @pytest.mark.parametrize(
        "counter_method, title",
        [
            ("get_all_time_orders_count", "При создании нового заказа счётчик «Выполнено за всё время» увеличивается"),
            ("get_today_orders_count", "При создании нового заказа счётчик «Выполнено за сегодня» увеличивается"),
        ]
    )
    def test_order_counter_increases(self, driver, new_user, counter_method, title):
        email, password = new_user
        page = MainPage(driver)

        allure.dynamic.title(title)

        page.open_login_page()
        page.enter_email(email)
        page.enter_password(password)
        page.click_login()
        page.wait_main_page_after_login()
        page.click_order_feed()

        count = getattr(page, counter_method)()

        page.click_constructor()
        page.drag_ingredient_to_basket()
        page.click_order_button()
        page.wait_for_order_number()
        page.click_modal_close_button()
        page.wait_main_page_after_login()
        page.click_order_feed()

        new_count = getattr(page, counter_method)()

        assert new_count > count


    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_number_in_progress(self, driver, new_user):
        email, password = new_user
        page = MainPage(driver)
        page.open_login_page()
        page.enter_email(email)
        page.enter_password(password)
        page.click_login()
        page.wait_main_page_after_login()
        page.drag_ingredient_to_basket()
        page.click_order_button()
        page.wait_for_order_number()
        my_order = page.get_order_number()
        page.click_modal_close_button()
        page.click_order_feed()
        page.wait_for_order_in_progress(my_order)
        orders = page.get_in_progress_orders()

        assert any(str(my_order) in order for order in orders)
