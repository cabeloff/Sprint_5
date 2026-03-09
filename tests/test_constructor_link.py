from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
 
def test_constructor_link_from_profile_success(account_generator):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/register")
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Имя"]/parent::*/input').send_keys(account_generator['user_name'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//button[text()="Зарегистрироваться"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))

    driver.get("https://stellarburgers.education-services.ru/login")
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/button[text()="Войти"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/button[text()="Оформить заказ"]')))
    
    driver.find_element(By.XPATH, './/a[@href="/account"]/p[text()="Личный Кабинет"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/button[text()="Сохранить"]')))
    
    driver.find_element(By.XPATH, './/a[@href="/"]/p[text()="Конструктор"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/button[text()="Оформить заказ"]')))
    
    assert driver.find_element(By.XPATH, './/h1[@class="text text_type_main-large mb-5 mt-10"]').text == 'Соберите бургер'

    driver.quit()

def test_logo_link_from_profile_success(account_generator):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/register")
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Имя"]/parent::*/input').send_keys(account_generator['user_name'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//button[text()="Зарегистрироваться"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))

    driver.get("https://stellarburgers.education-services.ru/login")
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/button[text()="Войти"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/button[text()="Оформить заказ"]')))
    
    driver.find_element(By.XPATH, './/a[@href="/account"]/p[text()="Личный Кабинет"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/button[text()="Сохранить"]')))
    
    driver.find_element(By.XPATH, './/div[@class="AppHeader_header__logo__2D0X2"]/a[@href="/"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/button[text()="Оформить заказ"]')))
    
    assert driver.find_element(By.XPATH, './/h1[@class="text text_type_main-large mb-5 mt-10"]').text == 'Соберите бургер'

    driver.quit()