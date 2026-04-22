# Diplom_3 — UI автотесты (Selenium + Pytest)

## Описание проекта

Автоматизированные UI-тесты для сервиса Stellar Burgers.

Проверяется:
- главная страница
- конструктор
- лента заказов
- создание заказа
- счётчики заказов
- появление заказа в разделе «В работе»

---

## Технологии

- Python 3.12
- Selenium
- Pytest
- Allure
- Requests (для API создания пользователя)

---

## Структура проекта


Diplom_3/
│
├── locators/ # локаторы страниц
├── pages/ # Page Object Model
├── tests/ # тесты
│
├── api.py # эндпоинты API
├── helpers.py # генерация данных
├── urls.py # URL страниц
├── conftest.py # фикстуры pytest
│
├── requirements.txt
└── README.md
