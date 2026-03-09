from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
 
def test_profile_link_from_main_page_success(account_generator):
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
    
    assert driver.find_element(By.XPATH, './/p[@class="Account_text__fZAIn text text_type_main-default"]').text == 'В этом разделе вы можете изменить свои персональные данные'
    
    driver.quit()
