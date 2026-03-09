# Sprint_5
./tests/test_registration.py
    test_registration_valid_cred_success - проверка успешной регистрации с валидными данными
    test_registration_invalid_password_fault - получение ошибки при вводе неправильного пароля

./tests/test_login.py
    test_login_from_main_page_login_button_success - проверка входа по кнопке "Войти а аккаунт" на главной странице
    test_login_from_main_page_profile_link_success - проверка входа по кнопке "Личный кабинет" на главной странице
    test_login_via_link_in_registration_form_success - проверка входа по кнопке "Войти" в форме регистрации
    test_login_via_link_in_password_restoration_form_success - проверка входа по кнопке "Войти" в форме восстановления пароля

./tests/test_profile.py
    test_profile_link_from_main_page_success - проверка перехода по клику на "Личный кабинет"

./tests/test_constructor_link.py
    test_constructor_link_from_profile_success - проверка перехода в конструктор по клику на "Конструктор"
    test_logo_link_from_profile_success - проверка перехода в конструктор по клику на логотип

./tests/test_logout.py
    test_logout_link_from_profile_success - проверка успешного выхода из аккаунта

./tests/test_constructor.py
    test_constructor_fillings_link_success - проверка перехода к разделу "Начинки"
    test_constructor_sauces_link_success - проверка перехода к разделу "Соусы"
    test_constructor_buns_link_success - проверка перехода к разделу "Булки"