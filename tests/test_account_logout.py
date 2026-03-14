from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from urls import REGISTRATION_PAGE
from locators import RegistrationFormLocators, LoginFormLocators, MainPageLocators, ProfilePageLocators
from helpers import account_generator

class TestAccountLogout:
        
    def test_logout_via_logout_button_in_profile_page_success(self, driver):  #Тест выхода из аккаунта через кнопку «Выход» в личном кабинете
        #Регистрация нового пользователя
        user_account = account_generator()
        driver.get(REGISTRATION_PAGE)
        driver.find_element(*RegistrationFormLocators.NAME_INPUT_FIELD).send_keys(user_account['user_name'])
        driver.find_element(*RegistrationFormLocators.EMAIL_INPUT_FIELD).send_keys(user_account['email'])
        driver.find_element(*RegistrationFormLocators.PASSWORD_INPUT_FIELD).send_keys(user_account['password'])
        driver.find_element(*RegistrationFormLocators.REGISTER_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))

        #Авторизация
        driver.find_element(*LoginFormLocators.EMAIL_INPUT_FIELD).send_keys(user_account['email'])
        driver.find_element(*LoginFormLocators.PASSWORD_INPUT_FIELD).send_keys(user_account['password'])
        driver.find_element(*LoginFormLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        
        #Переход в личный кабинет и нажатие кнопки "Выход"
        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(ProfilePageLocators.SAVE_BUTTON))
        driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()

        #При успешном выходе из аккаунта осуществляется переход на страницу входа
        assert WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))
