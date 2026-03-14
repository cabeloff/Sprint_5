from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from urls import REGISTRATION_PAGE
from locators import RegistrationFormLocators, LoginFormLocators
from helpers import account_generator, wrong_password_generator

class TestAccountRegistration:

    def test_registration_account_with_valid_data_success(self, driver):  #Тест регистрации нового пользователя на странице регистрации
        user_account = account_generator()
        driver.get(REGISTRATION_PAGE)
        driver.find_element(*RegistrationFormLocators.NAME_INPUT_FIELD).send_keys(user_account['user_name'])
        driver.find_element(*RegistrationFormLocators.EMAIL_INPUT_FIELD).send_keys(user_account['email'])
        driver.find_element(*RegistrationFormLocators.PASSWORD_INPUT_FIELD).send_keys(user_account['password'])
        driver.find_element(*RegistrationFormLocators.REGISTER_BUTTON).click()
        
        #При успешной регистрации открывается страница входа в аккаунт
        assert WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))
    
    def test_registration_account_with_invalid_password_fault(self, driver):  #Тест регистрации нового пользователя с невалидным паролем
        user_account = account_generator()
        driver.get(REGISTRATION_PAGE)
        driver.find_element(*RegistrationFormLocators.NAME_INPUT_FIELD).send_keys(user_account['user_name'])
        driver.find_element(*RegistrationFormLocators.EMAIL_INPUT_FIELD).send_keys(user_account['email'])
        driver.find_element(*RegistrationFormLocators.PASSWORD_INPUT_FIELD).send_keys(wrong_password_generator())
        driver.find_element(*RegistrationFormLocators.REGISTER_BUTTON).click()
        
        #При вводе невалидного пароля появляется сообщение об ошибке
        assert WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.PASSWORD_ERROR_MESSAGE))
