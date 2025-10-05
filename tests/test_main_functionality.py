import allure
from src.pages.constructor_page import ConstructorPage
from src.pages.feed_page import FeedPage
from src.pages.login_page import LoginPage


@allure.suite("UI")
@allure.feature("Проверка основного функционала")
class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_go_constructor(self, driver):
        page = ConstructorPage(driver)
        page.open()
        page.go_constructor()
        assert page.is_visible(page.CONSTRUCTOR_HERO) is True

    @allure.title("Переход по клику на «Лента заказов»")
    def test_go_feed(self, driver):
        page = ConstructorPage(driver)
        page.open()
        page.go_feed()
        feed = FeedPage(driver)
        assert feed.is_visible(feed.FEED_TITLE) is True

    @allure.title("Клик по ингредиенту — открывается модалка с деталями")
    def test_open_ingredient_modal(self, driver):
        page = ConstructorPage(driver)
        page.open()
        page.open_first_bun_modal()
        assert page.is_visible(page.INGREDIENT_DETAILS_TITLE) is True

    @allure.title("Модалка ингредиента закрывается по крестику")
    def test_close_ingredient_modal(self, driver):
        page = ConstructorPage(driver)
        page.open()
        page.open_first_bun_modal()
        page.close_modal()
        assert page.wait_invisible(page.INGREDIENT_DETAILS_TITLE, timeout=10) is True

    @allure.title("Добавление ингредиента увеличивает счётчик на карточке")
    def test_counter_increases_after_dnd(self, driver):
        page = ConstructorPage(driver)
        page.open()

        # проверим на булке
        page.click(page.TAB_BUNS)
        before = page.get_counter(page.FIRST_BUN_CARD)
        page.drag_first_bun()
        after = page.get_counter(page.FIRST_BUN_CARD)
        assert after > before

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_place_order_logged_in(self, driver):
        # логин
        login = LoginPage(driver)
        login.open()
        login.login()  # берёт логин/пароль из test_data

        # собираем и оформляем
        page = ConstructorPage(driver)
        page.open()

        page.drag_first_bun()
        page.drag_first_filling()
        order_number = page.place_order_get_number()

        assert order_number > 0
