import allure
import pytest

from data import ORDER_DATA
from pages.main_page import MainPage
from pages.order_page import OrderPage


class TestOrder:

    @allure.title('Позитивный сценарий заказа самоката')
    @pytest.mark.parametrize(
        'order_data, order_button',
        [
            (ORDER_DATA[0], 'top'),
            (ORDER_DATA[1], 'bottom')
        ]
    )
    def test_successful_order(
        self,
        driver,
        order_data,
        order_button
    ):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open_main_page()
        main_page.accept_cookies()

        if order_button == 'top':
            main_page.click_top_order_button()
        else:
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

        success_message = order_page.get_success_message()

        assert 'Заказ оформлен' in success_message