from .base_page import BasePage
from .locators import BasketPageLocators


class BasketPage(BasePage):
    def should_not_be_basket_items(self):
        # Проверить что в корзине нет добавленных товаров
        assert self.is_not_element_present(*BasketPageLocators.BASKET_ITEMS), \
            "Товары в корзине были найдены, но должны отсутствовать"

    def should_empty_basket_message(self):
        # Проверить наличие текста о пустой корзине
        assert self.is_element_present(*BasketPageLocators.EMPTY_BASKET_MESSAGE), \
            "Сообщение о пустой корзине не найдено"