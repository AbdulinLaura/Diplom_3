from selenium.webdriver.common.by import By
import allure

from src.pages.base_page import BasePage


class ResetPasswordPage(BasePage):
    SHOW_PASSWORD_BTN = (By.XPATH,
                         "//input[@type='password']/following-sibling::div[contains(@class,'input__icon')]")  # я не понимаю на что завязываться там
    PASSWORD_FIELD = (By.XPATH, "//input[@name='Введите новый пароль']")
    SAVE_BUTTON = (By.XPATH, "//form//button[normalize-space()='Сохранить']")

    def is_opened(self) -> bool:
        on_url = "/reset-password" in self.current_url()
        return on_url and (self.is_visible(self.SAVE_BUTTON) or self.is_visible(self.PASSWORD_FIELD))

    def redirected_to_forgot(self) -> bool:
        return "/forgot-password" in self.current_url()

    @allure.step("Кликаем по «глазу» и проверяем, что поле получило фокус (подсветилось)")
    def toggle_sets_focus(self) -> bool:
        pwd = self.wait_present(self.PASSWORD_FIELD)
        self.click(self.SHOW_PASSWORD_BTN)
        return self.driver.switch_to.active_element == pwd

    @allure.step("Кликаем по «глазу» и проверяем смену типа input (password ↔ text)")
    def toggle_changes_type(self) -> bool:
        el = self.wait_present(self.PASSWORD_FIELD)
        before = el.get_attribute("type") or ""
        self.click(self.SHOW_PASSWORD_BTN)
        after = el.get_attribute("type") or ""
        return before != after
