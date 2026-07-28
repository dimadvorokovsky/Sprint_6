from selenium.webdriver.common.by import By


class MainPageLocators:
    TOP_ORDER_BUTTON = (
        By.XPATH,
        ".//div[contains(@class, 'Header_Nav')]/button[text()='Заказать']"
    )

    BOTTOM_ORDER_BUTTON = (
        By.XPATH,
        ".//div[contains(@class, 'Home_FinishButton')]/button[text()='Заказать']"
    )

    SCOOTER_LOGO = (
        By.XPATH,
        ".//a[@href='/']"
    )

    YANDEX_LOGO = (
        By.XPATH,
        ".//a[contains(@href, 'yandex')]"
    )

    COOKIE_BUTTON = (
        By.XPATH,
        ".//button[text()='да все привыкли']"
    )

    @staticmethod
    def question(index):
        return By.ID, f'accordion__heading-{index}'

    @staticmethod
    def answer(index):
        return By.ID, f'accordion__panel-{index}'