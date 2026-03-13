from selenium.webdriver.support import expected_conditions
from urls import REGISTRATION_PAGE
from locators import RegistrationFormLocators, LoginFormLocators, MainPageLocators, ProfilePageLocators, ConstructorLocators

class TestConstrutorLinksNavigatonInProfile:
        
    def test_constructor_button_in_profile_page_opens_constructor_success(self, driver, wait, account_generator):  #Тест перехода в конструктор по кнопке "Конструктор" в личном кабинете
        #Регистрация нового пользователя
        driver.get(REGISTRATION_PAGE)
        driver.find_element(*RegistrationFormLocators.NAME_INPUT_FIELD).send_keys(account_generator['user_name'])
        driver.find_element(*RegistrationFormLocators.EMAIL_INPUT_FIELD).send_keys(account_generator['email'])
        driver.find_element(*RegistrationFormLocators.PASSWORD_INPUT_FIELD).send_keys(account_generator['password'])
        driver.find_element(*RegistrationFormLocators.REGISTER_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))

        #Авторизация
        driver.find_element(*LoginFormLocators.EMAIL_INPUT_FIELD).send_keys(account_generator['email'])
        driver.find_element(*LoginFormLocators.PASSWORD_INPUT_FIELD).send_keys(account_generator['password'])
        driver.find_element(*LoginFormLocators.LOGIN_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        
        #Переход в личный кабинет и клик по ссылке "Конструктор"
        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(ProfilePageLocators.SAVE_BUTTON))
        driver.find_element(*ProfilePageLocators.CONSTRUCTOR_BUTTON).click()

        #При клике по кнопке осуществляется переход в конструктор (на главную страницу)
        assert wait.until(expected_conditions.visibility_of_element_located(ConstructorLocators.BURGER_BUILDER_HEADER))

    def test_logo_in_profile_page_opens_constructor_success(self, driver, wait, account_generator):  #Тест перехода в конструктор при клике по логотипу в личном кабинете
        #Регистрация нового пользователя
        driver.get(REGISTRATION_PAGE)
        driver.find_element(*RegistrationFormLocators.NAME_INPUT_FIELD).send_keys(account_generator['user_name'])
        driver.find_element(*RegistrationFormLocators.EMAIL_INPUT_FIELD).send_keys(account_generator['email'])
        driver.find_element(*RegistrationFormLocators.PASSWORD_INPUT_FIELD).send_keys(account_generator['password'])
        driver.find_element(*RegistrationFormLocators.REGISTER_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_HEADER))

        #Авторизация
        driver.find_element(*LoginFormLocators.EMAIL_INPUT_FIELD).send_keys(account_generator['email'])
        driver.find_element(*LoginFormLocators.PASSWORD_INPUT_FIELD).send_keys(account_generator['password'])
        driver.find_element(*LoginFormLocators.LOGIN_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        
        #Переход в личный кабинет и клик по логотипу
        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(ProfilePageLocators.SAVE_BUTTON))
        driver.find_element(*ProfilePageLocators.HEADER_LOGO).click()

        #При клике по логотипу осуществляется переход в конструктор (на главную страницу)
        assert wait.until(expected_conditions.visibility_of_element_located(ConstructorLocators.BURGER_BUILDER_HEADER))
