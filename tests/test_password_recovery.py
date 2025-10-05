import allure
import pytest

from src.pages.login_page import LoginPage
from src.pages.forgot_password_page import ForgotPasswordPage
from src.pages.reset_password_page import ResetPasswordPage
from src.test_data import TEST_USER_EMAIL


@allure.suite("UI")
@allure.feature("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title("Переход на страницу восстановления по кнопке «Восстановить пароль»")
    def test_go_to_forgot_password_page(self, driver):
        login = LoginPage(driver)
        login.open()
        login.go_to_forgot()

        forgot = ForgotPasswordPage(driver)
        assert forgot.is_opened() is True

    @allure.title("Ввод почты и клик по кнопке «Восстановить»")
    def test_submit_email_on_forgot(self, driver):
        forgot = ForgotPasswordPage(driver)
        forgot.open()
        forgot.submit(TEST_USER_EMAIL)
        # страница осталась открыта (форма отправлена)
        assert forgot.is_opened() is True

    @allure.title("Кнопка «показать/скрыть» делает поле активным (подсвечивает) на /reset-password")
    @pytest.mark.skip("Тест работает через раз")
    def test_toggle_password_focus_on_reset(self, driver):
        # сначала открывает страницу /forgot
        forgot = ForgotPasswordPage(driver)
        forgot.open()
        forgot.submit(TEST_USER_EMAIL)
        page = ResetPasswordPage(driver)
        assert page.toggle_sets_focus() is True
        assert page.is_opened() is True

    @allure.title("Кнопка «показать/скрыть» меняет тип поля (password <-> text) на /reset-password")
    def test_toggle_password_type_on_reset(self, driver):
        forgot = ForgotPasswordPage(driver)
        forgot.open()
        forgot.submit(TEST_USER_EMAIL)
        page = ResetPasswordPage(driver)
        assert page.toggle_changes_type() is True
        assert page.is_opened() is True

