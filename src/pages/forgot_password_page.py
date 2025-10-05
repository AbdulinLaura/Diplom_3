from selenium.webdriver.common.by import By
import allure
from src.pages.base_page import BasePage
from src.test_data import BASE_URL


class ForgotPasswordPage(BasePage):
    PAGE_TITLE = (By.XPATH, "//a[normalize-space()='Восстановить пароль']")
    EMAIL_INPUT = (By.XPATH, "//form//input[@name='name']")
    RESTORE_BUTTON = (By.XPATH, "//form//button[normalize-space()='Восстановить']")

    @allure.step("Открываем страницу восстановления пароля")
    def open(self):
        self.open_url(f"{BASE_URL}/forgot-password")

    @allure.step("Страница восстановления открыта?")
    def is_opened(self) -> bool:
        return ("/forgot-password" in self.current_url()) and self.is_visible(self.RESTORE_BUTTON)

    @allure.step("Отправляем форму восстановления: email={email}")
    def submit(self, email: str):
        self.type(self.EMAIL_INPUT, email)
        self.click(self.RESTORE_BUTTON)
