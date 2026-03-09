from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
 
def test_constructor_fillings_link_success():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    
    driver.find_element(By.XPATH, './/span[text()="Начинки"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/p[text()="Мясо бессмертных моллюсков Protostomia"]'))).is_displayed()
    
    assert driver.find_element(By.XPATH, '//p[text()="Мясо бессмертных моллюсков Protostomia"]').is_displayed()

    driver.quit()
    
def test_constructor_sauces_link_success():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    
    driver.find_element(By.XPATH, './/span[text()="Начинки"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/p[text()="Мясо бессмертных моллюсков Protostomia"]'))).is_displayed()
    
    driver.find_element(By.XPATH, './/span[text()="Соусы"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/p[text()="Соус Spicy-X"]'))).is_displayed()
    
    assert driver.find_element(By.XPATH, '//p[text()="Соус Spicy-X"]').is_displayed()

    driver.quit()
    
def test_constructor_buns_link_success():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    
    driver.find_element(By.XPATH, './/span[text()="Начинки"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/p[text()="Мясо бессмертных моллюсков Protostomia"]'))).is_displayed()
    
    driver.find_element(By.XPATH, './/span[text()="Булки"]').click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, './/p[text()="Флюоресцентная булка R2-D3"]'))).is_displayed()
    
    assert driver.find_element(By.XPATH, '//p[text()="Флюоресцентная булка R2-D3"]').is_displayed()

    driver.quit()