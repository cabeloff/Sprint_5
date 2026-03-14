from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from urls import MAIN_PAGE, REGISTRATION_PAGE, PASSWORD_RESTORATION_PAGE
from locators import RegistrationFormLocators, LoginFormLocators, MainPageLocators, PasswordRestorationFormLocators
from helpers import account_generator

class TestAccountLoginButtonsAndLinks:
        
    def test_login_via_login_button_in_main_page_success(self, driver):  #Тест входа через кнопку «Войти в аккаунт» на главной странице
        #Регистрация нового пользователя
        user_account = account_generator()
        driver.get(REGISTRATION_PAGE)
        driver.find_element(*RegistrationFormLocators.NAME_INPUT_FIELD).send_keys(user_account['user_name'])
        driver.find_element(*RegistrationFormLocators.EMAIL_INPUT_FIELD).send_keys(user_account['email'])
        driver.find_element(*RegistrationFormLocators.PASSWORD_INPUT_FIELD).send_keys(user_account['password'])
        driver.find_element(*RegistrationFormLocators.REGISTER_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))
        
        #Переход на главную страницу и нажатие кнопки "Войти в аккаунт"
        driver.get(MAIN_PAGE)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON))
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))
        
        #Авторизация в форме авторизации
        driver.find_element(*LoginFormLocators.EMAIL_INPUT_FIELD).send_keys(user_account['email'])
        driver.find_element(*LoginFormLocators.PASSWORD_INPUT_FIELD).send_keys(user_account['password'])
        driver.find_element(*LoginFormLocators.LOGIN_BUTTON).click()
        
        #При успешной авторизации осуществялется переход на главную страницу с активной кнопкой "Оформить заказ"        
        assert WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        
    def test_login_via_profile_button_in_header_success(self, driver): #Тест входа через кнопку «Личный кабинет» в шапке
        #Регистрация нового пользователя
        user_account = account_generator()
        driver.get(REGISTRATION_PAGE)
        driver.find_element(*RegistrationFormLocators.NAME_INPUT_FIELD).send_keys(user_account['user_name'])
        driver.find_element(*RegistrationFormLocators.EMAIL_INPUT_FIELD).send_keys(user_account['email'])
        driver.find_element(*RegistrationFormLocators.PASSWORD_INPUT_FIELD).send_keys(user_account['password'])
        driver.find_element(*RegistrationFormLocators.REGISTER_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))
        
        #Переход на главную страницу и нажатие кнопки "Личный кабинет"
        driver.get(MAIN_PAGE)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON))
        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))
        
        #Авторизация в форме авторизации
        driver.find_element(*LoginFormLocators.EMAIL_INPUT_FIELD).send_keys(user_account['email'])
        driver.find_element(*LoginFormLocators.PASSWORD_INPUT_FIELD).send_keys(user_account['password'])
        driver.find_element(*LoginFormLocators.LOGIN_BUTTON).click()
        
        #При успешной авторизации осуществялется переход на главную страницу с активной кнопкой "Оформить заказ"        
        assert WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        
    def test_login_via_login_link_in_registration_form_success(self, driver): #Тест входа через ссылку "Войти" в форме регистрации
        #Регистрация нового пользователя
        user_account = account_generator()
        driver.get(REGISTRATION_PAGE)
        driver.find_element(*RegistrationFormLocators.NAME_INPUT_FIELD).send_keys(user_account['user_name'])
        driver.find_element(*RegistrationFormLocators.EMAIL_INPUT_FIELD).send_keys(user_account['email'])
        driver.find_element(*RegistrationFormLocators.PASSWORD_INPUT_FIELD).send_keys(user_account['password'])
        driver.find_element(*RegistrationFormLocators.REGISTER_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))
        
        #Переход в форму регистрации и нажатие ссылки "Войти"
        driver.get(REGISTRATION_PAGE)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegistrationFormLocators.REGISTER_BUTTON))
        driver.find_element(*RegistrationFormLocators.LOGIN_LINK).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))
        
        #Авторизация в форме авторизации
        driver.find_element(*LoginFormLocators.EMAIL_INPUT_FIELD).send_keys(user_account['email'])
        driver.find_element(*LoginFormLocators.PASSWORD_INPUT_FIELD).send_keys(user_account['password'])
        driver.find_element(*LoginFormLocators.LOGIN_BUTTON).click()
        
        #При успешной авторизации осуществялется переход на главную страницу с активной кнопкой "Оформить заказ"        
        assert WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))

        
    def test_login_via_link_in_password_restoration_form_success(self, driver): #Тест входа через ссылку "Войти" в форме восстановления пароля
        #Регистрация нового пользователя
        user_account = account_generator()
        driver.get(REGISTRATION_PAGE)
        driver.find_element(*RegistrationFormLocators.NAME_INPUT_FIELD).send_keys(user_account['user_name'])
        driver.find_element(*RegistrationFormLocators.EMAIL_INPUT_FIELD).send_keys(user_account['email'])
        driver.find_element(*RegistrationFormLocators.PASSWORD_INPUT_FIELD).send_keys(user_account['password'])
        driver.find_element(*RegistrationFormLocators.REGISTER_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))
        
        #Переход в форму регистрации и нажатие ссылки "Войти"
        driver.get(PASSWORD_RESTORATION_PAGE)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(PasswordRestorationFormLocators.LOGIN_LINK))
        driver.find_element(*PasswordRestorationFormLocators.LOGIN_LINK).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))
        
        #Авторизация в форме авторизации
        driver.find_element(*LoginFormLocators.EMAIL_INPUT_FIELD).send_keys(user_account['email'])
        driver.find_element(*LoginFormLocators.PASSWORD_INPUT_FIELD).send_keys(user_account['password'])
        driver.find_element(*LoginFormLocators.LOGIN_BUTTON).click()
        
        #При успешной авторизации осуществялется переход на главную страницу с активной кнопкой "Оформить заказ"        
        assert WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
