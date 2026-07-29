import allure

from data import BASE_URL, DZEN_URL
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Открыть главную страницу Яндекс Самоката')
    def open_main_page(self):
        self.open(BASE_URL)

    @allure.step('Закрыть баннер cookie')
    def accept_cookies(self):
        self.click_element(MainPageLocators.COOKIE_BUTTON)

    @allure.step('Нажать верхнюю кнопку «Заказать»')
    def click_top_order_button(self):
        self.click_element(MainPageLocators.TOP_ORDER_BUTTON)

    @allure.step('Нажать нижнюю кнопку «Заказать»')
    def click_bottom_order_button(self):
        self.click_element(MainPageLocators.BOTTOM_ORDER_BUTTON)

    @allure.step('Нажать на вопрос с индексом {index}')
    def click_question(self, index):
        self.click_element(MainPageLocators.question(index))

    @allure.step('Получить текст ответа с индексом {index}')
    def get_answer_text(self, index):
        return self.get_text(MainPageLocators.answer(index))

    @allure.step('Нажать на логотип Самоката')
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step('Нажать на логотип Яндекса')
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)

    @allure.step('Открыть Дзен в новом окне')
    def open_dzen_in_new_window(self):
        original_window = self.driver.current_window_handle

        self.click_yandex_logo()
        self.switch_to_new_window(original_window)
        self.wait_for_url_contains('dzen.ru')

    @allure.step('Проверить открытие главной страницы Дзена')
    def is_dzen_opened(self):
        return 'dzen.ru' in self.driver.current_url

    @allure.step('Проверить открытие главной страницы Самоката')
    def is_main_page_opened(self):
        return self.is_current_url(BASE_URL)