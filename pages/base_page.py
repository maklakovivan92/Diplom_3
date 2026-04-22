from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys

TIMEOUT = 20

class BasePage:
    # Инициализация драйвера
    def __init__(self, driver):
        self.driver = driver

    # Открыть страницу по URL
    def open(self, url):
        self.driver.get(url)

    # Подождать видимости элемента
    def wait_for_element(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
    
    # Подождать исчезновения элемента
    def wait_for_element_close(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))

    # Кликнуть на элемент через JavaScript (обход перекрытий)
    def js_click(self, locator):
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    # Перетащить из А в Б
    def drag_ingredient(self, locator_A, locator_B):
        element_A = self.wait_for_element(locator_A)
        element_B = self.wait_for_element(locator_B)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(element_A, element_B).perform()

    # Выполнить drag-and-drop для Firefox
    def drag_and_drop_with_js(self, element, target):
        actions = ActionChains(self.driver)
        actions.click_and_hold(element).pause(1).move_to_element(target).pause(1).release().perform()
        self.driver.execute_script("""
            arguments[0].dispatchEvent(new MouseEvent('drop', {bubbles: true}));
            arguments[1].dispatchEvent(new MouseEvent('dragend', {bubbles: true}));
        """, target, element)

    # Выполнить обычный drag-and-drop для Chrome
    def drag_and_drop_standard(self, element, target):
        actions = ActionChains(self.driver)
        actions.drag_and_drop(element, target).perform()   

    # Ввод текста в поле
    def enter_text(self, locator, text):
        element = self.wait_for_element(locator)
        element.send_keys(text) 

    # Получение текста элемента
    def get_text(self, locator):
        element = self.wait_for_element(locator)
        return element.text

    # Ожидание, что в элементе появился настоящий текст номера заказа
    def wait_for_order_number_text(self, locator):
        return WebDriverWait(self.driver, 20).until(
            lambda driver: (
                driver.find_element(*locator).text.strip() != ""
                and driver.find_element(*locator).text.strip() != "9999"
                and driver.find_element(*locator).text.strip().isdigit()
            )
        )

    # Ожидание, что в списке В Работе появится номер заказа
    def wait_for_elements(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_all_elements_located(locator))
    