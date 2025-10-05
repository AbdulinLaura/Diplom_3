import allure
from src.pages.login_page import LoginPage
from src.pages.profile_page import ProfilePage


@allure.suite("UI")
@allure.feature("Личный кабинет")
class TestProfile:

    @allure.title("Переход по клику на «Личный кабинет»")
    def test_open_profile(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login()  # берёт email/пароль из test_data

        profile = ProfilePage(driver)
        profile.click(profile.PROFILE_HEADER)  # клик по Личный кабинет в шапке
        assert profile.is_opened() is True

    @allure.title("Переход в раздел «История заказов»")
    def test_go_to_order_history(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login()

        profile = ProfilePage(driver)
        profile.open()            # открываем /account
        profile.go_history()      # кликаем История заказов
        assert "/account/order-history" in profile.current_url()

    @allure.title("Выход из аккаунта")
    def test_logout(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login()

        profile = ProfilePage(driver)
        profile.open()
        profile.logout()  # клик Выход
        # после логаута видна форма входа
        assert login.is_visible(login.SUBMIT_BUTTON) is True
