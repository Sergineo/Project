from .base_page import BasePage
from .locators import MainPageLocators


class MainPage(BasePage):
    def __init__(self, *args, **kwargs):
        # Инициализация главной страницы с наследованием от BasePage
        super(MainPage, self).__init__(*args, **kwargs)
