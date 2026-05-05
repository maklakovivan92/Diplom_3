from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[@href='/']") # Кнопка "Конструктор"
    FEED_BUTTON = (By.XPATH, "//a[@href='/feed']") # Кнопка "Лента заказов"
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[contains(text(), 'Соберите бургер')]") # Надпись "Соберите бургер"
    FEED_TITLE = (By.XPATH, "//h1[contains(text(), 'Лента заказов')]") # Надпись "Лента заказов"
    INGREDIENT_ITEM = (By.XPATH, "//a[contains(@href, '/ingredient/') and .//p[contains(text(), 'Флюоресцентная булка')]]") # Ингредиент
    INGREDIENT_MODAL_TITLE = (By.XPATH, "//h2[contains(text(), 'Детали ингредиента')]") # Надпись "Детали ингредиента" в модальном окне
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]") # Крестик закрытия в модальном окне
    TOP_BUN_DROP_AREA = (By.XPATH,"//div[contains(@class, 'constructor-element_pos_top')]") # Перетяните булочку сюда
    COUNTER_INGREDIENT = (By.XPATH, "//a[contains(@href, '/ingredient/') and .//p[contains(text(), 'Флюоресцентная булка')]]//p[contains(@class, 'counter_counter')]") # Счётчик ингредиента
    ALL_TIME_ORDERS_COUNT = (By.XPATH, "//p[contains(text(), 'Выполнено за все время')]/following-sibling::p") # Счётчик заказов за всё время
    TODAY_ORDERS_COUNT = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня')]/following-sibling::p") # Счётчик заказов за сегодня
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']") # Кнопка "Оформить заказ"
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'text_type_digits-large')]") # Мой номер заказа
    IN_PROGRESS_ORDERS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]//li") # Номер заказа В Работе
