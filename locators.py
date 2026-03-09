
input_name = './/form[starts-with(@class,"Auth_form")]//label[text()="Имя"]/parent::*/input' # Поле ввода имени на странице регистрации
input_email = './/form[starts-with(@class,"Auth_form")]//label[text()="Email"]/parent::*/input' # Поле ввода email на странице регистрации и входа
input_password = './/form[starts-with(@class,"Auth_form")]//label[text()="Пароль"]/parent::*/input' # Поле ввода пароля на странице регистрации и входа
button_submit = './/form[starts-with(@class,"Auth_form")]//button[text()="Зарегистрироваться"]' # Кнопка «Зарегистрироваться» на странице регистрации

button_login_submit = './/button[text()="Войти"]' # Кнопка «Войти» на странице входа
header_login = './/div[starts-with(@class, "Auth_login")]/h2[text()="Вход"]' # Заголовок «Вход» на  странице входа

button_order_create = './/button[text()="Оформить заказ"]' # Кнопка «Оформить заказ» на главном экране
link_profile = './/a[@href="/account"]/p[text()="Личный Кабинет"]' # Ссылка «Личный Кабинет» в шапке сайта
link_constructor = './/a[@href="/"]/p[text()="Конструктор"]' # Ссылка «Конструктор» в шапке сайта (ведёт на главную)
link_logo = './/div[@class="AppHeader_header__logo__2D0X2"]/a[@href="/"]' # Логотип в шапке сайта (ведёт на главную)
header_burger_builder = './/h1[@class="text text_type_main-large mb-5 mt-10"]' # Заголовок «Соберите бургер» на главной странице
header_fillings = './/span[text()="Начинки"]' # Вкладка «Начинки» в конструкторе бургеров
header_sauces = './/span[text()="Соусы"]' # Вкладка «Соусы» в конструкторе бургеров
header_buns = './/span[text()="Булки"]' # Вкладка «Булки» в конструкторе бургеров
ingredient_filling_protostomia = './/p[text()="Мясо бессмертных моллюсков Protostomia"]' # Ингредиент: мясо бессмертных моллюсков Protostomia
ingredient_sauce_spicyx = './/p[text()="Соус Spicy-X"]' # Ингредиент: соус Spicy-X
ingredient_bun_r2d3 = './/p[text()="Флюоресцентная булка R2-D3"]' # Ингредиент: Флюоресцентная булка R2-D3

button_main_login = './/button[text()="Войти в аккаунт"]' # Кнопка «Войти в аккаунт» на главной странице
link_auth_login = './/a[@href="/login"]' # Ссылка для перехода на страницу входа (в формах регистрации и восстановления пароля)
account_button = './/a[@href="/account"]' # Кнопка «Личный кабинет» 

button_logout = './/button[text()="Выход"]' # Кнопка «Выход» в личном кабинете
text_profile_description = './/p[@class="Account_text__fZAIn text text_type_main-default"]' # Текст описания раздела профиля: «В этом разделе вы можете изменить свои персональные данные»
button_profile_save = './/button[text()="Сохранить"]' # Кнопка «Сохранить» в личном кабинете
