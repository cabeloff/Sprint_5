import pytest
import random
import string

@pytest.fixture
def account_generator():
    user_name = 'Тест Тестеров'
    email = f'ruslangalimyanov40{random.randint(100, 999)}@yandex.ru'
    characters = string.ascii_letters + string.digits + '!@#$%^&*'
    password = ''
    for i in range(8):
        password += random.choice(characters)
    return {
        'user_name': user_name,
        'email': email,
        'password': password
    }
    
@pytest.fixture
def wrong_password_generator():
    characters = string.ascii_letters + string.digits + '!@#$%^&*'
    wrong_password = ''
    for i in range(random.randint(1, 5)):
        wrong_password += random.choice(characters)
    return wrong_password
