import os

import pytest
from dotenv import load_dotenv

from utils.helpers import get_driver, login

load_dotenv()


@pytest.fixture()
def driver():
    driver = get_driver()
    yield driver
    driver.quit()


@pytest.fixture()
def logged_in_driver(driver):
    username = os.getenv("SAUCE_USERNAME", "standard_user")
    password = os.getenv("SAUCE_PASSWORD", "secret_sauce")
    login(driver, username, password)
    return driver
