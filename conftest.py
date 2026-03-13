import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from helpers import generate_account, generate_wrong_password

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 3)

@pytest.fixture
def account_generator():
    return generate_account()

@pytest.fixture
def wrong_password_generator():
    return generate_wrong_password()
