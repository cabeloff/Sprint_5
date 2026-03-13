from selenium.webdriver.support import expected_conditions
from urls import REGISTRATION_PAGE
from locators import RegistrationFormLocators, LoginFormLocators, MainPageLocators, ProfilePageLocators

class TestProfileLinkNavigation:

    def test_opens_profile_page_via_profile_link_from_main_page_success(self, driver, wait, account_generator):  #Тест перехода в личный кабинет по ссылке "Личный кабинет" в шапке сайта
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
        
        #Переход в личный кабинет по ссылке "Личный кабинет" в шапке сайта
        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()
        
        #При успешном переходе в личный кабинет на странице отображается кнопка Сохранить
        assert wait.until(expected_conditions.visibility_of_element_located(ProfilePageLocators.SAVE_BUTTON))
