from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from urls import REGISTRATION_PAGE
from locators import RegistrationFormLocators, LoginFormLocators, MainPageLocators, ProfilePageLocators
from helpers import account_generator

class TestProfileLinkNavigation:

    def test_opens_profile_page_via_profile_link_from_main_page_success(self, driver):  #Тест перехода в личный кабинет по ссылке "Личный кабинет" в шапке сайта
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
        
        #Переход в личный кабинет по ссылке "Личный кабинет" в шапке сайта
        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()
        
        #При успешном переходе в личный кабинет на странице отображается кнопка Сохранить
        assert WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(ProfilePageLocators.SAVE_BUTTON))
