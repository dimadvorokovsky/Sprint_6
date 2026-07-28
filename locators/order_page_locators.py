from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Первая часть формы заказа
    NAME_INPUT = (
        By.XPATH,
        ".//input[@placeholder='* Имя']"
    )

    SURNAME_INPUT = (
        By.XPATH,
        ".//input[@placeholder='* Фамилия']"
    )

    ADDRESS_INPUT = (
        By.XPATH,
        ".//input[@placeholder='* Адрес: куда привезти заказ']"
    )

    METRO_INPUT = (
        By.XPATH,
        ".//input[@placeholder='* Станция метро']"
    )

    PHONE_INPUT = (
        By.XPATH,
        ".//input[@placeholder='* Телефон: на него позвонит курьер']"
    )

    NEXT_BUTTON = (
        By.XPATH,
        ".//button[contains(@class, 'Button_Middle') and text()='Далее']"
    )

    # Вторая часть формы заказа
    DATE_INPUT = (
        By.XPATH,
        ".//input[@placeholder='* Когда привезти самокат']"
    )

    RENT_PERIOD_FIELD = (
        By.CLASS_NAME,
        'Dropdown-placeholder'
    )

    COMMENT_INPUT = (
        By.XPATH,
        ".//input[@placeholder='Комментарий для курьера']"
    )

    ORDER_BUTTON = (
        By.XPATH,
        ".//div[contains(@class, 'Order_Buttons')]"
        "/button[text()='Заказать']"
    )

    # Окно подтверждения заказа
    CONFIRM_ORDER_BUTTON = (
        By.XPATH,
        ".//div[contains(@class, 'Order_Modal')]"
        "//button[text()='Да']"
    )

    SUCCESS_MODAL = (
        By.XPATH,
        ".//div[contains(@class, 'Order_ModalHeader') "
        "and contains(text(), 'Заказ оформлен')]"
    )

    # Логотип Самоката — именно ссылка
    SCOOTER_LOGO = (
        By.XPATH,
        ".//a[contains(@class, 'Header_LogoScooter')]"
    )

    # Логотип Яндекса — именно ссылка
    YANDEX_LOGO = (
        By.XPATH,
        ".//a[contains(@class, 'Header_LogoYandex')]"
    )

    @staticmethod
    def metro_station(station_name):
        return (
            By.XPATH,
            f".//div[contains(@class, 'select-search__select')]"
            f"//div[text()='{station_name}']"
        )

    @staticmethod
    def rent_period(period):
        return (
            By.XPATH,
            f".//div[contains(@class, 'Dropdown-option') "
            f"and text()='{period}']"
        )

    @staticmethod
    def scooter_colour(colour):
        return (
            By.ID,
            colour
        )