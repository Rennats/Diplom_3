import pytest
import requests

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from src.config import Config
from src.helpers import get_signup_data


@pytest.fixture(scope="session")
def api_user():
    # Генерация данных пользователя
    email, password, name = get_signup_data()

    # Регистрация пользователя
    response = requests.post(Config.API_REGISTER_URL, json={"email": email, "password": password, "name": name})
    assert response.status_code == 200, \
        f"Ожидался код ответа 200, получен {response.status_code}\nСообщение:\n'{response.text}'"
    token = response.json()["accessToken"]

    yield {"email": email, "password": password, "name": name}

    # Удаление созданного пользователя
    response = requests.delete(Config.API_DELETE_URL, headers={"Authorization": token})
    assert response.status_code == 202, \
        f"Ожидался код ответа 202, получен {response.status_code}\nСообщение:\n'{response.text}'"

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        options = ChromeOptions()
        driver = webdriver.Chrome(options = options)
    elif request.param == "firefox":
        options = FirefoxOptions()
        driver = webdriver.Firefox(options = options)

    driver.maximize_window()
    driver.get(Config.BASE_URL)

    yield driver

    driver.quit()
