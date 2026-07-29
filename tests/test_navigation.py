import allure

from pages.main_page import MainPage
from pages.order_page import OrderPage


class TestNavigation:

    @allure.title('Переход на главную страницу Самоката по логотипу')
    def test_scooter_logo_opens_main_page(self, driver):
        order_page = OrderPage(driver)
        main_page = MainPage(driver)

        order_page.open_order_page()
        order_page.click_scooter_logo()

        assert main_page.is_main_page_opened()

    @allure.title('Переход на главную страницу Дзена по логотипу Яндекса')
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.accept_cookies()
        main_page.open_dzen_in_new_window()

        assert main_page.is_dzen_opened()