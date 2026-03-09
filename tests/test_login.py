from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

def test_login_from_main_page_login_button_success(account_generator):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/register")
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Имя"]/parent::*/input').send_keys(account_generator['user_name'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//button[text()="Зарегистрироваться"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))

    driver.get("https://stellarburgers.education-services.ru")
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/button[text()="Войти в аккаунт"]')))
    
    driver.find_element(By.XPATH, './/button[text()="Войти в аккаунт"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/button[text()="Войти"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/button[text()="Оформить заказ"]')))
    
    assert driver.find_element(By.XPATH, './/button[text()="Оформить заказ"]').text == 'Оформить заказ'
    
    driver.quit()
    
def test_login_from_main_page_profile_link_success(account_generator):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/register")
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Имя"]/parent::*/input').send_keys(account_generator['user_name'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//button[text()="Зарегистрироваться"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))

    driver.get("https://stellarburgers.education-services.ru")
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/button[text()="Войти в аккаунт"]')))
    
    driver.find_element(By.XPATH, './/a[@href="/account"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/button[text()="Войти"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/button[text()="Оформить заказ"]')))
    
    assert driver.find_element(By.XPATH, './/button[text()="Оформить заказ"]').text == 'Оформить заказ'
    
    driver.quit()
    
def test_login_via_link_in_registration_form_success(account_generator):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/register")
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Имя"]/parent::*/input').send_keys(account_generator['user_name'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//button[text()="Зарегистрироваться"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))

    driver.get("https://stellarburgers.education-services.ru/register")
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/a[@href="/login"]')))
    
    driver.find_element(By.XPATH, './/a[@href="/login"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/button[text()="Войти"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/button[text()="Оформить заказ"]')))
    
    assert driver.find_element(By.XPATH, './/button[text()="Оформить заказ"]').text == 'Оформить заказ'
    
    driver.quit()
    
def test_login_via_link_in_password_restoration_form_success(account_generator):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/register")
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Имя"]/parent::*/input').send_keys(account_generator['user_name'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//button[text()="Зарегистрироваться"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))

    driver.get("https://stellarburgers.education-services.ru/forgot-password")
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/a[@href="/login"]')))
    
    driver.find_element(By.XPATH, './/a[@href="/login"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/button[text()="Войти"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/button[text()="Оформить заказ"]')))
    
    assert driver.find_element(By.XPATH, './/button[text()="Оформить заказ"]').text == 'Оформить заказ'
    
    driver.quit()