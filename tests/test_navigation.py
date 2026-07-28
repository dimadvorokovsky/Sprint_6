import allure
from selenium.webdriver.support.ui import WebDriverWait

from data import BASE_URL, DZEN_URL
from pages.main_page import MainPage
from pages.order_page import OrderPage


class TestNavigation:

    @allure.title('Переход на главную страницу Самоката по логотипу')
    def test_scooter_logo_opens_main_page(self, driver):
        order_page = OrderPage(driver)

        order_page.open_order_page()
        order_page.click_scooter_logo()

        WebDriverWait(driver, 10).until(
            lambda current_driver:
            current_driver.current_url.rstrip('/')
            == BASE_URL.rstrip('/')
        )

        assert driver.current_url.rstrip('/') == BASE_URL.rstrip('/')

    @allure.title('Переход на главную страницу Дзена по логотипу Яндекса')
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.accept_cookies()

        original_window = driver.current_window_handle
        main_page.click_yandex_logo()

        WebDriverWait(driver, 10).until(
            lambda current_driver:
            len(current_driver.window_handles) == 2
        )

        new_window = next(
            window
            for window in driver.window_handles
            if window != original_window
        )

        driver.switch_to.window(new_window)

        WebDriverWait(driver, 20).until(
            lambda current_driver:
            'dzen.ru' in current_driver.current_url
        )

        assert 'dzen.ru' in driver.current_url