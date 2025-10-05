from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:
    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # навигация
    def open_url(self, url: str):
        self.driver.get(url)

    def current_url(self) -> str:
        return self.driver.current_url

    # ожидания
    def wait_present(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def is_visible(self, locator) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    # действия
    def scroll_to(self, locator):
        el = self.wait_present(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", el)
        return el

    # клики строим на одном скролле
    def click(self, locator):
        el = self.scroll_to(locator)
        try:
            self.wait_clickable(locator).click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", el)

    def get_text(self, locator) -> str:
        return self.wait_visible(locator).text

    def type(self, locator, text: str, clear: bool = False):
        el = self.wait_present(locator)
        if clear:
            el.clear()
        el.send_keys(text)

    def drag_and_drop(self, src_locator, dst_locator):
        src = self.wait_visible(src_locator)
        dst = self.wait_visible(dst_locator)
        ActionChains(self.driver).drag_and_drop(src, dst).perform()

    def wait_invisible(self, locator, timeout: int = 10) -> bool:
        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )
        return True

    def wait_till_numbers_changes(self, locator, timeout: int = 40, bad_values: tuple[str, ...] = ("", "9999")):
        def _ready(_driver):
            try:
                txt = self.driver.find_element(*locator).text
                digits = "".join(ch for ch in txt if ch.isdigit())
                return digits if (digits not in bad_values) else False
            except Exception:
                return False

        WebDriverWait(self.driver, timeout).until(_ready)

    def find(self, locator):
        return self.driver.find_element(*locator)
