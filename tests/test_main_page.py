import allure
from pages.main_page import *
from pages.base_page import *
from urls import *


class TestMainPage:

    @allure.title("Переход по клику на «Конструктор»")
    def test_click_on_constructor(self, driver):
        page = MainPage(driver)
        page.open_feed_page()
        page.click_constructor()
        url = page.url()

        assert url == MAIN_PAGE_URL
        assert page.is_constructor_page_opened()
        

    @allure.title("Переход по клику на «Лента заказов»")
    def test_click_on_the_order_feed(self, driver):
        page = MainPage(driver)
        page.open_main_page()
        page.click_order_feed()
        url = page.url()

        assert url == FEED_PAGE_URL
        assert page.is_order_feed_page_opened()


    @allure.title("Открывается модальное окно при клике на ингредиент")
    def test_click_on_ingredient_opens_modal(self, driver):
        page = MainPage(driver)
        page.open_main_page()
        page.click_ingredient()

        assert page.is_ingredient_modal_opened()


    @allure.title("Модальное окно ингредиента закрывается кликом по крестику")
    def test_ingredient_modal_closes_by_click_on_close_button(self, driver):
        page = MainPage(driver)
        page.open_main_page()
        page.click_ingredient()
        page.click_modal_close_button()

        assert page.is_close_modal_window()


    @allure.title("Счётчик ингредиента увеличивается при перетаскивании в конструктор")
    def test_ingredient_counter_increases_after_drag_and_drop(self, driver):
        page = MainPage(driver)
        page.open_main_page()
        counter = page.get_ingredient_counter()
        page.drag_ingredient_to_basket()
        new_counter = page.get_ingredient_counter()

        assert new_counter > counter
