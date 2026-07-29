import allure

from selenium.webdriver.common.keys import Keys

from data import ORDER_URL
from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step('Открыть страницу заказа')
    def open_order_page(self):
        self.open(ORDER_URL)

    @allure.step('Заполнить имя: {name}')
    def set_name(self, name):
        self.find_element(
            OrderPageLocators.NAME_INPUT
        ).send_keys(name)

    @allure.step('Заполнить фамилию: {surname}')
    def set_surname(self, surname):
        self.find_element(
            OrderPageLocators.SURNAME_INPUT
        ).send_keys(surname)

    @allure.step('Заполнить адрес: {address}')
    def set_address(self, address):
        self.find_element(
            OrderPageLocators.ADDRESS_INPUT
        ).send_keys(address)

    @allure.step('Выбрать станцию метро: {station_name}')
    def set_metro_station(self, station_name):
        self.find_element(
            OrderPageLocators.METRO_INPUT
        ).send_keys(station_name)

        self.click_element(
            OrderPageLocators.metro_station(station_name)
        )

    @allure.step('Заполнить телефон: {phone}')
    def set_phone(self, phone):
        self.find_element(
            OrderPageLocators.PHONE_INPUT
        ).send_keys(phone)

    @allure.step('Нажать кнопку «Далее»')
    def click_next_button(self):
        self.click_element(
            OrderPageLocators.NEXT_BUTTON
        )

    @allure.step('Заполнить первую часть формы заказа')
    def fill_customer_form(
        self,
        name,
        surname,
        address,
        station_name,
        phone
    ):
        self.set_name(name)
        self.set_surname(surname)
        self.set_address(address)
        self.set_metro_station(station_name)
        self.set_phone(phone)
        self.click_next_button()

    @allure.step('Выбрать дату доставки: {date}')
    def set_delivery_date(self, date):
        date_input = self.find_element(
            OrderPageLocators.DATE_INPUT
        )

        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)

    @allure.step('Выбрать срок аренды: {period}')
    def set_rent_period(self, period):
        self.click_element(
            OrderPageLocators.RENT_PERIOD_FIELD
        )

        self.click_element(
            OrderPageLocators.rent_period(period)
        )

    @allure.step('Выбрать цвет самоката: {colour}')
    def select_scooter_colour(self, colour):
        self.click_element(
            OrderPageLocators.scooter_colour(colour)
        )

    @allure.step('Добавить комментарий: {comment}')
    def set_comment(self, comment):
        self.find_element(
            OrderPageLocators.COMMENT_INPUT
        ).send_keys(comment)

    @allure.step('Нажать кнопку «Заказать» в форме')
    def click_order_button(self):
        self.click_element(
            OrderPageLocators.ORDER_BUTTON
        )

    @allure.step('Подтвердить заказ')
    def confirm_order(self):
        self.click_element(
            OrderPageLocators.CONFIRM_ORDER_BUTTON
        )

    @allure.step('Заполнить вторую часть формы заказа')
    def fill_rent_form(
        self,
        date,
        period,
        colour,
        comment
    ):
        self.set_delivery_date(date)
        self.set_rent_period(period)
        self.select_scooter_colour(colour)
        self.set_comment(comment)
        self.click_order_button()
        self.confirm_order()

    @allure.step('Проверить отображение окна успешного заказа')
    def is_success_modal_visible(self):
        return self.is_element_visible(
            OrderPageLocators.SUCCESS_MODAL
        )

    @allure.step('Нажать на логотип Самоката')
    def click_scooter_logo(self):
        self.click_element(
            OrderPageLocators.SCOOTER_LOGO
        )

    @allure.step('Нажать на логотип Яндекса')
    def click_yandex_logo(self):
        self.click_element(
            OrderPageLocators.YANDEX_LOGO
        )