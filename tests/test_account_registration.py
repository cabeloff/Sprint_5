from selenium.webdriver.support import expected_conditions
from urls import REGISTRATION_PAGE
from locators import RegistrationFormLocators, LoginFormLocators

class TestAccountRegistration:
        
    def test_registration_account_with_valid_data_success(self, driver, wait, account_generator):  #Тест регистрации нового пользователя на странице регистрации
        driver.get(REGISTRATION_PAGE)
        driver.find_element(*RegistrationFormLocators.NAME_INPUT_FIELD).send_keys(account_generator['user_name'])
        driver.find_element(*RegistrationFormLocators.EMAIL_INPUT_FIELD).send_keys(account_generator['email'])
        driver.find_element(*RegistrationFormLocators.PASSWORD_INPUT_FIELD).send_keys(account_generator['password'])
        driver.find_element(*RegistrationFormLocators.REGISTER_BUTTON).click()
        
        #При успешной регистрации открывается страница входа в аккаунт
        assert wait.until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))
    
    def test_registration_account_with_invalid_password_fault(self, driver, wait, account_generator, wrong_password_generator):  #Тест регистрации нового пользователя с невалидным паролем
        driver.get(REGISTRATION_PAGE)
        driver.find_element(*RegistrationFormLocators.NAME_INPUT_FIELD).send_keys(account_generator['user_name'])
        driver.find_element(*RegistrationFormLocators.EMAIL_INPUT_FIELD).send_keys(account_generator['email'])
        driver.find_element(*RegistrationFormLocators.PASSWORD_INPUT_FIELD).send_keys(wrong_password_generator)
        driver.find_element(*RegistrationFormLocators.REGISTER_BUTTON).click()
        
        #При вводе невалидного пароля появляется сообщение об ошибке
        assert wait.until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.PASSWORD_ERROR_MESSAGE))
