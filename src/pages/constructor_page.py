from selenium.webdriver.common.by import By
import allure
from src.pages.base_page import BasePage
from src.test_data import BASE_URL
from selenium.webdriver.support.ui import WebDriverWait


class ConstructorPage(BasePage):
    # навигация / заголовки
    CONSTRUCTOR_LINK = (By.XPATH, "//p[normalize-space()='Конструктор']")
    FEED_LINK = (By.XPATH, "//header//a[contains(@href,'/feed')]")
    PROFILE_LINK = (By.XPATH, "//header//a[contains(@href,'/account')]")
    CONSTRUCTOR_HERO = (By.XPATH, "//h1[normalize-space()='Соберите бургер']")
    FEED_TITLE = (By.XPATH, "//p[normalize-space()='Лента Заказов']")

    # Табы
    TAB_SAUCES = (By.XPATH, "//span[normalize-space()='Соусы']")
    TAB_FILLINGS = (By.XPATH, "//span[normalize-space()='Начинки']")
    TAB_BUNS = (By.XPATH, "//span[normalize-space()='Булки']")

    # Первая карточка ингредиента + её счётчик
    FIRST_BUN_CARD = (By.XPATH, "(//section[contains(@class,'BurgerIngredients')]//a[@draggable='true'])[1]")

    FIRST_FILLING_CARD = (By.XPATH, "//h2[normalize-space()='Начинки']/following::ul[contains(@class,"
                                    "'BurgerIngredients_ingredients__list')][1]//a[@draggable='true'][1]")

    REL_COUNTER = (By.XPATH, ".//div[contains(@class,'counter')]/p")



    # Зона конструктора и кнопка Оформить заказ
    CONSTRUCTOR_DROP = (By.XPATH, "//section[contains(@class,'BurgerConstructor')]")
    ORDER_BUTTON = (By.XPATH, "//button[normalize-space()='Оформить заказ']")
    MODAL_ROOT = (By.XPATH, "//*[contains(@class,'Modal_modal_opened')]")

    # Модалка ингредиента
    INGREDIENT_DETAILS_TITLE = (By.XPATH, "//h2[normalize-space()='Детали ингредиента']")
    MODAL_CLOSE_BUTTON = (By.XPATH, "(//button[@type='button'])[1]")

    # номер заказа в модалке оформления заказа
    ORDER_NUMBER = (By.XPATH,
                    "//*[contains(@class,'Modal_modal_opened')]//*[contains(@class,'text_type_digits-large') and "
                    "normalize-space()]")

    @allure.step("Открываем главную («Конструктор»)")
    def open(self):
        self.open_url(f"{BASE_URL}/")
        self.wait_visible(self.CONSTRUCTOR_HERO)

    @allure.step("Кликаем «Конструктор»")
    def go_constructor(self):
        self.click(self.CONSTRUCTOR_LINK)
        self.wait_visible(self.CONSTRUCTOR_HERO)

    @allure.step("Кликаем «Лента заказов»")
    def go_feed(self):
        self.click(self.FEED_LINK)

    @allure.step("Нажимаем на раздел с булками")
    def click_on_tab_buns(self):
        self.click(self.TAB_BUNS)

    @allure.step("Открываем модалку первого ингредиента")
    def open_first_bun_modal(self):
        self.click(self.FIRST_BUN_CARD)
        self.wait_visible(self.INGREDIENT_DETAILS_TITLE)

    @allure.step("Закрываем модалку")
    def close_modal(self):
        self.click(self.MODAL_CLOSE_BUTTON)

    @allure.step("Получаем числовое значение каунтера на первой булке")
    def get_first_bun_counter(self) -> int:
        text = self._get_counter(self.FIRST_BUN_CARD)
        return int(text)

    @allure.step("Выбираем и перетаскиваем первую из списка булочку в конструктор")
    def drag_first_bun(self):
        self.click(self.TAB_BUNS)
        self.drag_and_drop(self.FIRST_BUN_CARD, self.CONSTRUCTOR_DROP)

    @allure.step("Выбираем и перетаскиваем первый из списка соус в конструктор")
    def drag_first_filling(self):
        self.click(self.TAB_FILLINGS)
        self.scroll_to(self.FIRST_FILLING_CARD)
        self.drag_and_drop(self.FIRST_FILLING_CARD, self.CONSTRUCTOR_DROP)

    @allure.step("Оформляем заказ и возвращаем номер")
    def place_order_get_number(self) -> int:
        self.click(self.ORDER_BUTTON)
        self.wait_till_numbers_changes(self.ORDER_NUMBER)
        num_text = self.get_text(self.ORDER_NUMBER)
        return int(num_text)

    @allure.step("Ждем пока модалка ингредиента закроется")
    def wait_till_ingredient_modal_is_closed(self):
        return self.wait_invisible(self.INGREDIENT_DETAILS_TITLE, timeout=10)

    @allure.step("Страница конструктор открыта?")
    def is_page_constructor_visible(self):
        return self.is_visible(self.CONSTRUCTOR_HERO)

    @allure.step("Модалка ингридиента открыта?")
    def is_ingredient_modal_visible(self):
        return self.is_visible(self.INGREDIENT_DETAILS_TITLE)

    def _get_counter(self, card_locator) -> int:
        text = self.find(card_locator).find_element(*self.REL_COUNTER).text
        return int(text)
