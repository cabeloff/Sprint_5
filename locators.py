from selenium.webdriver.common.by import By

class RegistrationFormLocators:
    NAME_INPUT_FIELD = [By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Имя"]/parent::*/input']
    EMAIL_INPUT_FIELD = [By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input']
    PASSWORD_INPUT_FIELD = [By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input']
    REGISTER_BUTTON = [By.XPATH, './/form[starts-with(@class,"Auth_form")]//button[text()="Зарегистрироваться"]']
    LOGIN_LINK = [By.XPATH, './/a[@href="/login"]']
    PASSWORD_ERROR_MESSAGE = [By.XPATH, './/p[@class="input__error text_type_main-default"]']

class LoginFormLocators:
    EMAIL_INPUT_FIELD = [By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input']
    PASSWORD_INPUT_FIELD = [By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input']
    LOGIN_BUTTON = [By.XPATH, './/button[text()="Войти"]']
    LOGIN_HEADER = [By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]']

class MainPageLocators:
    LOGIN_BUTTON = [By.XPATH, './/button[text()="Войти в аккаунт"]']
    PROFILE_BUTTON = [By.XPATH, './/a[@href="/account"]']
    ORDER_BUTTON = [By.XPATH, './/button[text()="Оформить заказ"]']
    
class ConstructorLocators:
    BURGER_BUILDER_HEADER = [By.XPATH, './/h1[@class="text text_type_main-large mb-5 mt-10"]']
    FILLINGS_TAB = [By.XPATH, './/span[text()="Начинки"]']
    SAUCES_TAB = [By.XPATH, './/span[text()="Соусы"]']
    BUNS_TAB = [By.XPATH, './/span[text()="Булки"]']
    FILLINGS_SECTION_HEADER = [By.XPATH, './/h2[text()="Начинки"]']
    SAUCES_SECTION_HEADER = [By.XPATH, './/h2[text()="Соусы"]']
    BUNS_SECTION_HEADER = [By.XPATH, './/h2[text()="Булки"]']
    ACTIVE_FILLINGS_TAB = [By.XPATH, './/span[text()="Начинки"]/parent::div[contains(@class, "tab_tab_type_current__2BEPc")]']
    ACTIVE_SAUCES_TAB = [By.XPATH, './/span[text()="Соусы"]/parent::div[contains(@class, "tab_tab_type_current__2BEPc")]']
    ACTIVE_BUNS_TAB = [By.XPATH, './/span[text()="Булки"]/parent::div[contains(@class, "tab_tab_type_current__2BEPc")]']
    
class ProfilePageLocators:
    LOGOUT_BUTTON = [By.XPATH, './/button[text()="Выход"]']
    SAVE_BUTTON = [By.XPATH, './/button[text()="Сохранить"]']
    CONSTRUCTOR_BUTTON = [By.XPATH, './/a[@class="AppHeader_header__link__3D_hX" and @href="/"]']
    HEADER_LOGO = [By.CLASS_NAME, 'AppHeader_header__logo__2D0X2']

class PasswordRestorationFormLocators:
    LOGIN_LINK = [By.XPATH, './/a[@href="/login"]']
