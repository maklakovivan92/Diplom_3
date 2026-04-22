import allure
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage
from locators.main_page_locators import *
from locators.login_page_locators import *
from urls import *


class MainPage(BasePage):

    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.open(MAIN_PAGE_URL)

    @allure.step("Открыть страницу логина")
    def open_login_page(self):
        self.open(LOGIN_PAGE_URL)

    @allure.step("Открыть страницу ленты заказов")
    def open_feed_page(self):
        self.open(FEED_PAGE_URL)

    @allure.step("Нажать на «Конструктор»")
    def click_constructor(self):
        self.js_click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Нажать на «Лента заказов»")
    def click_order_feed(self):
        self.js_click(MainPageLocators.FEED_BUTTON)

    @allure.step("Получить url страницы")
    def url(self):
        return self.driver.current_url
    
    @allure.step("Проверить, что видна надпись «Соберите бургер»")
    def is_constructor_page_opened(self):
        return self.wait_for_element(MainPageLocators.CONSTRUCTOR_TITLE)
    
    @allure.step("Проверить, что видна надпись «Лента заказов»")
    def is_order_feed_page_opened(self):
        return self.wait_for_element(MainPageLocators.FEED_TITLE)
    
    @allure.step("Кликнуть по ингредиенту")
    def click_ingredient(self):
        self.js_click(MainPageLocators.INGREDIENT_ITEM)

    @allure.step("Проверить, что видна надпись «Детали ингредиента» в модальном окне")
    def is_ingredient_modal_opened(self):
        return self.wait_for_element(MainPageLocators.INGREDIENT_MODAL_TITLE)
    
    @allure.step("Нажать на крестик модалки")
    def click_modal_close_button(self):
        self.js_click(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Проверить, что надпись «Детали ингредиента» в модальном окне исчезла")
    def is_close_modal_window(self):
        return self.wait_for_element(MainPageLocators.INGREDIENT_MODAL_TITLE)

    @allure.step("Перетащить ингредиент в корзину")
    def drag_ingredient_to_basket(self):
        element = self.wait_for_element(MainPageLocators.INGREDIENT_ITEM)
        target = self.wait_for_element(MainPageLocators.TOP_BUN_DROP_AREA)
    
        browser_name = self.driver.capabilities.get('browserName', '').lower()
    
        if 'firefox' in browser_name:
            self.drag_and_drop_with_js(element, target)
        else:
            self.drag_and_drop_standard(element, target)

    @allure.step("Получить значение счётчика ингредиента")
    def get_ingredient_counter(self):
        ingredient = self.wait_for_element(MainPageLocators.COUNTER_INGREDIENT)
        counter_element = ingredient.find_element(*MainPageLocators.COUNTER_INGREDIENT)
        return int(counter_element.text)

    @allure.step("Ввести email")
    def enter_email(self, email):
        self.enter_text(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step("Ввести пароль")
    def enter_password(self, password):
        self.enter_text(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step("Нажать на кнопку «Войти»")
    def click_login(self):
        self.js_click(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Получить счётчик заказов за всё время")
    def get_all_time_orders_count(self):
        return int(self.get_text(MainPageLocators.ALL_TIME_ORDERS_COUNT))
    
    @allure.step("Получить счётчик заказов за сегодня")
    def get_today_orders_count(self):
        return int(self.get_text(MainPageLocators.TODAY_ORDERS_COUNT))
   
    @allure.step("Дождаться открытия главной страницы после логина")
    def wait_main_page_after_login(self):
        self.wait_for_element(MainPageLocators.CONSTRUCTOR_TITLE)
        self.wait_for_element(MainPageLocators.FEED_BUTTON)
        
    @allure.step("Нажать на кнопку «Оформить заказ»")
    def click_order_button(self):
        self.js_click(MainPageLocators.ORDER_BUTTON)

    @allure.step("Дождаться настоящего номера заказа")
    def wait_for_order_number(self):
        self.wait_for_order_number_text(MainPageLocators.ORDER_NUMBER)

    @allure.step("Получить номер заказа")
    def get_order_number(self):
        return self.get_text(MainPageLocators.ORDER_NUMBER)

    @allure.step("Получить номер заказа В Работе")
    def get_in_progress_orders(self):
        elements = self.wait_for_elements(MainPageLocators.IN_PROGRESS_ORDERS)
        return [el.text.strip() for el in elements if el.text.strip()]

    @allure.step("Ожидание, что в списке В Работе появится номер заказа")    
    def wait_for_order_in_progress(self, order_number):
        WebDriverWait(self.driver, 20).until(
            lambda driver: any(
                str(order_number) in el.text
                for el in driver.find_elements(*MainPageLocators.IN_PROGRESS_ORDERS)
            )
        )

