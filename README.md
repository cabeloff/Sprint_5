# Sprint_5
./tests/test_account_registration.py
    test_registration_account_with_valid_data_success - Проверка регистрации нового пользователя на странице регистрации
    test_registration_account_with_invalid_password_fault - Проверка регистрации нового пользователя с невалидным паролем

./tests/test_account_login_buttons_and_links.py
    test_login_via_login_button_in_main_page_success - Проверка входа через кнопку «Войти в аккаунт» на главной странице
    test_login_via_profile_button_in_header_success - Проверка входа через кнопку «Личный кабинет» в шапке
    test_login_via_login_link_in_registration_form_success - Проверка входа через ссылку "Войти" в форме регистрации
    test_login_via_link_in_password_restoration_form_success - Проверка входа через ссылку "Войти" в форме восстановления пароля

./tests/test_profile_link_navigation.py
    test_opens_profile_page_via_profile_link_from_main_page_success - Проверка перехода в личный кабинет по ссылке "Личный кабинет" в шапке сайта

./tests/test_construtor_links_navigaton_in_profile.py
    test_constructor_button_in_profile_page_opens_constructor_success - Проверка перехода в конструктор по кнопке "Конструктор" в личном кабинете
    test_logo_in_profile_page_opens_constructor_success - Проверка перехода в конструктор при клике по логотипу в личном кабинете

./tests/test_account_logout.py
    test_logout_via_logout_button_in_profile_page_success - Проверка выхода из аккаунта через кнопку «Выход» в личном кабинете

./tests/test_constructor_tabs_navigation.py
    test_constructor_filling_tab_activate_by_click_success - Проверка активации раздела "Начинки" при клике по табу
    test_constructor_sauces_tab_activate_by_click_success - Проверка активации раздела "Соусы" при клике по табу
    test_constructor_buns_tab_activate_by_click_success - Проверка активации раздела "Булки" при клике по табу