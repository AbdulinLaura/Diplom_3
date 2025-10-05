import allure
from selenium.webdriver.support.ui import WebDriverWait

from src.pages.feed_page import FeedPage
from src.pages.login_page import LoginPage
from src.pages.constructor_page import ConstructorPage
from src.pages.profile_page import ProfilePage


@allure.suite("UI")
@allure.feature("Лента заказов")
class TestOrdersFeed:

    @allure.title("После создания заказа: клик по карточке в ленте открывает модалку с деталями")
    def test_click_order_opens_modal_after_create(self, driver):
        # 1) логин + создаём любой заказ, чтобы карточки точно были
        login = LoginPage(driver)
        login.open()
        login.login()

        constructor = ConstructorPage(driver)
        constructor.open()
        constructor.drag_first_bun()
        constructor.drag_first_filling()
        order_no = constructor.place_order_get_number()
        assert order_no > 0

        # 2) открываем ленту и ждём, что там есть хотя бы одна карточка
        feed = FeedPage(driver)
        feed.open()
        WebDriverWait(driver, 20).until(lambda d: len(feed.feed_numbers()) > 0)

        # 3) открываем любую карточку (первую) и проверяем модалку
        feed.open_first_order_modal()
        assert feed.modal_open() is True
        assert feed.modal_order_number().isdigit()
        feed.close_modal()
        assert feed.wait_invisible(feed.ORDER_MODAL, timeout=10) is True

    @allure.title("Заказ из «История заказов» отображается в «Ленте заказов» (проверяем свежий)")
    def test_user_history_order_appears_in_feed(self, driver):
        # создаём новый заказ
        login = LoginPage(driver)
        login.open()
        login.login()

        constructor = ConstructorPage(driver)
        constructor.open()
        constructor.drag_first_bun()
        constructor.drag_first_filling()
        order_no = constructor.place_order_get_number()
        assert order_no > 0
        order_str = f"0{order_no}"

        # проверяем, что номер появился в ленте
        feed = FeedPage(driver)
        feed.open()
        WebDriverWait(driver, 25).until(lambda d: str(order_str) in feed.feed_numbers())
        assert str(order_str) in feed.feed_numbers()

        # проверяем, что номер появился в Истории заказов
        profile = ProfilePage(driver)
        profile.open()
        profile.go_history()
        WebDriverWait(driver, 25).until(lambda d: str(order_str) in profile.history_numbers())
        assert str(order_str) in profile.history_numbers()

    @allure.title("После нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_done_increases_after_order(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login()

        feed = FeedPage(driver)
        feed.open()
        total_before = feed.total_done()
        today_before = feed.today_done()

        # создаём заказ
        constructor = ConstructorPage(driver)
        constructor.open()
        constructor.drag_first_bun()
        constructor.drag_first_filling()
        assert constructor.place_order_get_number() > 0

        # проверяем рост счётчиков
        feed.open()
        WebDriverWait(driver, 25).until(lambda d: feed.total_done() > total_before)
        WebDriverWait(driver, 25).until(lambda d: feed.today_done() > today_before)
        assert feed.total_done() > total_before
        assert feed.today_done() > today_before

    @allure.title("После нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_today_done_increases_after_order(self, driver):
        # логин
        login = LoginPage(driver)
        login.open()
        login.login()

        # фиксируем текущее значение «за сегодня»
        feed = FeedPage(driver)
        feed.open()
        today_before = feed.today_done()

        # создаём новый заказ (булка + начинка)
        constructor = ConstructorPage(driver)
        constructor.open()
        constructor.drag_first_bun()
        constructor.drag_first_filling()
        assert constructor.place_order_get_number() > 0

        # возвращаемся в ленту и ждём увеличения счётчика
        feed.open()
        WebDriverWait(driver, 25).until(lambda d: feed.today_done() > today_before)
        assert feed.today_done() > today_before

    @allure.title("После оформления заказа его номер появляется в блоке «В работе»")
    def test_new_order_appears_in_progress(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login()

        constructor = ConstructorPage(driver)
        constructor.open()
        constructor.drag_first_bun()
        constructor.drag_first_filling()
        order_no = constructor.place_order_get_number()
        assert order_no > 0
        order_no_str = f"0{order_no}"

        feed = FeedPage(driver)
        feed.open()
        WebDriverWait(driver, 25).until(lambda d: str(order_no_str) in feed.in_progress_numbers())
        assert str(order_no_str) in feed.in_progress_numbers()

        # Хочу обсудить, почему для диплома предлагается платформа, которая работает нестабильно. Понимаю, что и в боевых проектах бывают недочёты, но количество критических ошибок в ключевых сценариях здесь слишком велико.
        # Если бы вы давали нормальную информацию, а не поверхностную - это еще ок
        # Если бы ваши кураторы вели нормальные вебинары и объясняли корректно тему - это тоже ок
        # Но обучение поверхностное, и вы требуете от нас в 3 раза больше знаний, что бы покрыть автотестами это д.....??
        # Складывается впечатление, что основное, чему научили, это гуглить информацию
