from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from urls import MAIN_PAGE
from locators import MainPageLocators, ConstructorLocators

class TestConstructorTabsNavigation:
    def test_constructor_filling_tab_activate_by_click_success(self, driver): #Проверка активации раздела "Начинки" при клике по табу
        #Переходим на главную страницу (конструктор) и кликаем по табу Начинки
        driver.get(MAIN_PAGE)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON))
        driver.find_element(*ConstructorLocators.FILLINGS_TAB).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(ConstructorLocators.FILLINGS_SECTION_HEADER)).is_displayed()
        
        #При успешной активации раздела, к элементу таба добавляется новый класс tab_tab_type_current__2BEPc 
        assert WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(ConstructorLocators.ACTIVE_FILLINGS_TAB))

    def test_constructor_sauces_tab_activate_by_click_success(self, driver): #Проверка активации раздела "Соусы" при клике по табу
        #Переходим на главную страницу (конструктор) и кликаем по табу Соусы
        driver.get(MAIN_PAGE)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON))
        driver.find_element(*ConstructorLocators.SAUCES_TAB).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(ConstructorLocators.SAUCES_SECTION_HEADER)).is_displayed()
        
        #При успешной активации раздела, к элементу таба добавляется новый класс tab_tab_type_current__2BEPc 
        assert WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(ConstructorLocators.ACTIVE_SAUCES_TAB))
        
    def test_constructor_buns_tab_activate_by_click_success(self, driver): #Проверка активации раздела "Булки" при клике по табу
        #Переходим на главную страницу (конструктор) и кликаем по табу Булки
        driver.get(MAIN_PAGE)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON))
        driver.find_element(*ConstructorLocators.SAUCES_TAB).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(ConstructorLocators.SAUCES_SECTION_HEADER)).is_displayed()
        driver.find_element(*ConstructorLocators.BUNS_TAB).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(ConstructorLocators.BUNS_SECTION_HEADER)).is_displayed()
        
        #При успешной активации раздела, к элементу таба добавляется новый класс tab_tab_type_current__2BEPc 
        assert WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(ConstructorLocators.ACTIVE_BUNS_TAB))
