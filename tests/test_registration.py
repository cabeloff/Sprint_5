from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

def test_registration_valid_cred_success(account_generator):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/register")
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Имя"]/parent::*/input').send_keys(account_generator['user_name'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(account_generator['password'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//button[text()="Зарегистрироваться"]').click()

    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]')))
    assert driver.current_url == "https://stellarburgers.education-services.ru/login"

    driver.quit()
    
def test_registration_invalid_password_fault(account_generator, wrong_password_generator):
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/register")
    
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Имя"]/parent::*/input').send_keys(account_generator['user_name'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input').send_keys(account_generator['email'])
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input').send_keys(wrong_password_generator)
    driver.find_element(By.XPATH, './/form[starts-with(@class,"Auth_form")]//button[text()="Зарегистрироваться"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/p[@class="input__error text_type_main-default"]')))

    assert driver.find_element(By.XPATH, './/p[@class="input__error text_type_main-default"]').text == 'Некорректный пароль'

    driver.quit()
