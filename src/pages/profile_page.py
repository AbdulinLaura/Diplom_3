from selenium.webdriver.common.by import By
import allure
from src.pages.base_page import BasePage
from src.test_data import BASE_URL


class ProfilePage(BasePage):
    PROFILE_HEADER = (
        By.XPATH, "//p[normalize-space()='Личный Кабинет']")
    LOADING_SPAN = (By.XPATH, "//div[normalize-space()='Загрузка...']")
    ORDERS_HISTORY_LINK = (By.XPATH, "//a[@href='/account/order-history']")
    LOGOUT_BUTTON = (By.XPATH, "//button[normalize-space()='Выход']")

    # список номеров заказов в истории
    HISTORY_ORDER_NUMBERS = (By.XPATH, "//main//li//p[starts-with(normalize-space(),'#')]")

    @allure.step("Открываем «Личный кабинет»")
    def open(self):
        self.open_url(f"{BASE_URL}/account")

    @allure.step("Открываем «Личный кабинет» через клик")
    def click_profile(self):
        return self.click(self.PROFILE_HEADER)

    @allure.step("Профиль открыт?")
    def is_opened(self) -> bool:
        return self.is_visible(self.PROFILE_HEADER)

    @allure.step("Переходим в «История заказов»")
    def go_history(self):
        self.click(self.ORDERS_HISTORY_LINK)

    @allure.step("Выходим из аккаунта")
    def logout(self):
        self.click(self.LOGOUT_BUTTON)

    @allure.step("Номера заказов в истории")
    def history_numbers(self) -> list[str]:
        nodes = self.driver.find_elements(*self.HISTORY_ORDER_NUMBERS)
        return [n.text.strip().lstrip("#") for n in nodes if n.text.strip()]

    @allure.step("Ждем пока надпись Загрузка исчезнет")
    def wait_till_loading_disapears(self):
        self.wait_invisible(locator=self.LOADING_SPAN, timeout=10)
