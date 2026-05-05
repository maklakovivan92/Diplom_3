from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
import allure

TIMEOUT = 20

class BasePage:
    
    def __init__(self, driver):
        self.driver = driver

    
    @allure.step("Открыть страницу по URL")
    def open(self, url):
        self.driver.get(url)

    
    @allure.step("Подождать видимость элемента")
    def wait_for_element(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
    
    
    @allure.step("Подождать исчезновение элемента")
    def wait_for_element_close(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))

    
    @allure.step("Кликнуть на элемент через JavaScript")
    def js_click(self, locator):
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    
    @allure.step("Перетащить элемент")
    def drag_ingredient(self, locator_A, locator_B):
        element_A = self.wait_for_element(locator_A)
        element_B = self.wait_for_element(locator_B)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(element_A, element_B).perform()

    
    @allure.step("Выполнить drag-and-drop для Firefox")
    def drag_and_drop_with_js(self, element, target):
        actions = ActionChains(self.driver)
        actions.click_and_hold(element).pause(1).move_to_element(target).pause(1).release().perform()
        self.driver.execute_script("""
            arguments[0].dispatchEvent(new MouseEvent('drop', {bubbles: true}));
            arguments[1].dispatchEvent(new MouseEvent('dragend', {bubbles: true}));
        """, target, element)

    
    @allure.step("Выполнить drag-and-drop для Chrome")
    def drag_and_drop_standard(self, element, target):
        actions = ActionChains(self.driver)
        actions.drag_and_drop(element, target).perform()   

    
    @allure.step("Ввести текст в поле")
    def enter_text(self, locator, text):
        element = self.wait_for_element(locator)
        element.send_keys(text) 

    
    @allure.step("Получить текст элемента")
    def get_text(self, locator):
        element = self.wait_for_element(locator)
        return element.text

    
    @allure.step("Дождаться настоящего номера заказа")
    def wait_for_order_number_text(self, locator):
        return WebDriverWait(self.driver, TIMEOUT).until(
            lambda driver: (
                driver.find_element(*locator).text.strip() != ""
                and driver.find_element(*locator).text.strip() != "9999"
                and driver.find_element(*locator).text.strip().isdigit()
            )
        )

    
    @allure.step("Дождаться появления элементов")
    def wait_for_elements(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_all_elements_located(locator))

    
    @allure.step("Получить url страницы")
    def url(self):
        return self.driver.current_url   


    @allure.step("Дождаться текста в списке элементов")
    def wait_for_text_in_elements(self, locator, expected_text, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            lambda driver: any(
                expected_text in element.text.strip()
                for element in driver.find_elements(*locator)
                if element.text.strip()
            )
        )


    @allure.step("Получить имя браузера")
    def get_browser_name(self):
        return self.driver.capabilities.get('browserName', '').lower()
    