from selenium.webdriver.common.by import By


class MainPageLocators:
    # Локатор ссылки на страницу логина
    LOGIN_LINK = (By.CSS_SELECTOR, "#login_link")


class LoginPageLocators:
    # Локатор формы логина
    LOGIN_FORM = (By.CSS_SELECTOR, "#login_form")
    # Локатор формы регистрации
    REGISTER_FORM = (By.CSS_SELECTOR, "#register_form")
    # Локатор поля email при регистрации
    REGISTER_EMAIL_INPUT = (By.CSS_SELECTOR, "#id_registration-email")
    # Локатор поля пароля при регистрации
    REGISTER_PASSWORD_INPUT = (By.CSS_SELECTOR, "#id_registration-password1")
    # Локатор поля подтверждения пароля
    REGISTER_REPEAT_PASSWORD_INPUT = (By.CSS_SELECTOR, "#id_registration-password2")
    # Локатор кнопки регистрации
    REGISTER_BTN = (By.NAME, "registration_submit")


class ProductPageLocators:
    # Локатор кнопки добавления товара в корзину
    ADD_TO_BASKET_BTN = (By.CSS_SELECTOR, ".btn-add-to-basket")
    # Локатор сообщения об успешном добавлении товара
    ALERT_SUCCESS = (By.CSS_SELECTOR, ".alert-success:first-of-type strong")
    # Локатор сообщения о стоимости корзины
    ALERT_BASKET_COST = (By.CSS_SELECTOR, ".alert-info strong")
    # Локатор заголовка товара
    H1 = (By.CSS_SELECTOR, "h1")
    # Локатор цены товара
    PRODUCT_COST = (By.CSS_SELECTOR, ".product_main .price_color")


class BasePageLocators:
    # Локатор иконки пользователя
    USER_ICON = (By.CSS_SELECTOR, ".icon-user")
    # Локатор ссылки на страницу логина
    LOGIN_LINK = (By.CSS_SELECTOR, "#login_link")
    # Локатор невалидной ссылки на логин (для негативных тестов)
    LOGIN_LINK_INVALID = (By.CSS_SELECTOR, "#login_link_inc")
    # Локатор ссылки на корзину в шапке сайта
    ADD_TO_CARD_LINK = (By.CSS_SELECTOR, ".basket-mini a.btn.btn-default")


class BasketPageLocators:
    # Локатор сообщения о пустой корзине
    EMPTY_BASKET_MESSAGE = (By.CSS_SELECTOR, "#content_inner p")
    # Локатор элементов товаров в корзине
    BASKET_ITEMS = (By.CSS_SELECTOR, ".basket-items")