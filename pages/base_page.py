from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def open(self, url):
        self.driver.get(url)

    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def click_element(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        ).click()

    def get_text(self, locator, timeout=10):
        return self.find_element(locator, timeout).text

    def is_element_visible(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
        return True

    def wait_for_url(self, expected_url, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.url_to_be(expected_url)
        )

    def wait_for_url_contains(self, url_part, timeout=20):
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains(url_part)
        )

    def is_current_url(self, expected_url):
        return self.driver.current_url.rstrip('/') == expected_url.rstrip('/')

    def switch_to_new_window(self, original_window, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.number_of_windows_to_be(2)
        )

        new_windows = set(self.driver.window_handles) - {original_window}
        new_window = new_windows.pop()

        self.driver.switch_to.window(new_window)