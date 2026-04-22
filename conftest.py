import pytest
import allure
import requests
from selenium import webdriver

from api import REGISTER_USER, DELETE_USER
from helpers import generate_payload_email_password_name


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param

    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()

    yield driver

    driver.quit()


@pytest.fixture
def new_user():
    with allure.step("Создать нового пользователя через API"):
        payload = generate_payload_email_password_name()
        create_response = requests.post(REGISTER_USER, json=payload)

        email = payload["email"]
        password = payload["password"]
        access_token = create_response.json().get("accessToken")

    yield email, password

    with allure.step("Удалить пользователя через API"):
        if access_token:
            headers = {"Authorization": access_token}
            requests.delete(DELETE_USER, headers=headers)
            
