import allure
from src.pages.base_page import BasePage
from selenium.webdriver.common.by import By
from src.test_data import BASE_URL, TEST_USER_EMAIL, TEST_USER_PASSWORD


class LoginPage(BasePage):
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")
    SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")
    CONSTRUCTOR_HERO = (By.XPATH, "//h1[normalize-space()='Соберите бургер']")
    FORGOT_LINK = (By.XPATH, "//a[contains(@href,'/forgot-password') or normalize-space()='Восстановить пароль']")

    @allure.step("Открываем страницу логина")
    def open(self):
        self.open_url(f"{BASE_URL}/login")

    @allure.step("Логин: email={email}")
    def login(self, email: str = TEST_USER_EMAIL, password: str = TEST_USER_PASSWORD):
        self.type(self.EMAIL_INPUT, email)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)
        self.wait_visible(self.CONSTRUCTOR_HERO)

    @allure.step("Переходим на страницу «Восстановить пароль»")
    def go_to_forgot(self):
        self.click(self.FORGOT_LINK)

    @allure.step("Кнопка Войти видима?")
    def is_submit_button_visible(self) -> bool:
        return self.is_visible(self.SUBMIT_BUTTON)