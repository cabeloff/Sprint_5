import random
import string

def account_generator(): #Генератор тестовых данных для аккаунта
    user_name = 'Тест Тестеров'
    email = f'ruslangalimyanov40_{random.randint(1000, 9999)}@yandex.ru'
    characters = string.ascii_letters + string.digits + '!@#$%^&*'
    password = ''
    for i in range(8):
        password += random.choice(characters)
    return {
        'user_name': user_name,
        'email': email,
        'password': password
    }

def wrong_password_generator(): #Генератор невалидного пароля
    characters = string.ascii_letters + string.digits + '!@#$%^&*'
    wrong_password = ''
    for i in range(random.randint(1, 5)):
        wrong_password += random.choice(characters)
    return wrong_password
