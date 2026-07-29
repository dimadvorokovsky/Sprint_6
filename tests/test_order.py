import allure

from data import ORDER_DATA
from pages.main_page import MainPage
from pages.order_page import OrderPage


class TestOrder:

    @allure.title('Позитивный сценарий заказа через верхнюю кнопку «Заказать»')
    def test_successful_order_from_top_button(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        order_data = ORDER_DATA[0]

        main_page.open_main_page()
        main_page.accept_cookies()
        main_page.click_top_order_button()

        order_page.fill_customer_form(
            order_data['name'],
            order_data['surname'],
            order_data['address'],
            order_data['station_name'],
            order_data['phone']
        )

        order_page.fill_rent_form(
            order_data['date'],
            order_data['period'],
            order_data['colour'],
            order_data['comment']
        )

        assert order_page.is_success_modal_visible()

    @allure.title('Позитивный сценарий заказа через нижнюю кнопку «Заказать»')
    def test_successful_order_from_bottom_button(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        order_data = ORDER_DATA[1]

        main_page.open_main_page()
        main_page.accept_cookies()
        main_page.click_bottom_order_button()

        order_page.fill_customer_form(
            order_data['name'],
            order_data['surname'],
            order_data['address'],
            order_data['station_name'],
            order_data['phone']
        )

        order_page.fill_rent_form(
            order_data['date'],
            order_data['period'],
            order_data['colour'],
            order_data['comment']
        )

        assert order_page.is_success_modal_visible()