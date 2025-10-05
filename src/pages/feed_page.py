from selenium.webdriver.common.by import By
import allure
from src.pages.base_page import BasePage
from src.test_data import BASE_URL


class FeedPage(BasePage):
    FEED_LINK = (By.XPATH, "//header//a[contains(@href,'/feed')]")
    FEED_TITLE = (By.XPATH, "//h1[normalize-space()='Лента заказов']")

    # cписок карточек в ленте:
    FEED_ORDER_NUMBERS = (By.XPATH, "//main//a[starts-with(@href,'/feed/')]//p[starts-with(normalize-space(),'#')]")

    # модалка заказа
    FIRST_ORDER_MODAL = (By.XPATH, "//a[starts-with(@href,'/feed/')][1]")
    ORDER_MODAL = (By.XPATH, "//*[contains(@class,'Modal_modal_opened')]")
    MODAL_CONTENT_TITLE = (By.XPATH, "//p[normalize-space()='Cостав']")
    ORDER_NUMBER = (By.XPATH, "//*[contains(@class,'Modal_modal_opened')]//*[contains(@class,'text_type_digits-large')]")
    ORDERS_NUMBERS = (By.XPATH, "//main//a[starts-with(@href,'/feed/')]//p[starts-with(normalize-space(),'#')]")
    CLOSE_BTN = (By.XPATH, "//*[contains(@class,'Modal_modal_opened')]//button[.//*[name()='svg']]")

    MODAL_ORDER_NUMBER = (By.XPATH, "//*[contains(@class,'Modal_modal_opened')]//p[starts-with(., '#')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//*[contains(@class,'Modal_modal_opened')]//button[.//*[name()='svg']]")

    # счётчики:
    TOTAL_DONE = (By.XPATH, "//*[contains(translate(normalize-space(),'Ёё','Ее'),'Выполнено за все "
                            "время')]/following-sibling::*[contains(@class,'digits')][1]")
    TODAY_DONE = (By.XPATH, "//*[contains(normalize-space(),'Выполнено за сегодня')]/following-sibling::*[contains("
                            "@class,'digits')][1]")

    # блок «В работе» — номера заказов (список)
    IN_PROGRESS_NUMBERS = (
        By.XPATH, "//p[normalize-space()='В работе:']/following::ul[1]//li[contains(@class,'digits')]")

    # переход в историю заказов пользователя
    PROFILE_LINK = (By.XPATH, "//header//a[contains(@href,'/account')]")
    HISTORY_LINK = (By.XPATH, "//a[contains(@href,'/account/order-history')]")
    # cписок заказов в истории (чтобы сверить с лентой)
    HISTORY_ORDER_NUMBERS = (By.XPATH, "//main//li//p[starts-with(normalize-space(),'#')]")

    @allure.step("Открываем «Ленту заказов»")
    def open(self):
        self.open_url(f"{BASE_URL}/feed")
        self.wait_visible(self.FEED_TITLE)

    @allure.step("Открываем модалку первого заказа в ленте")
    def open_first_order_modal(self):
        self.click(self.FIRST_ORDER_MODAL)
        self.wait_visible(self.ORDER_MODAL)

    @allure.step("Модалка открыта?")
    def modal_open(self) -> bool:
        return self.is_visible(self.ORDER_MODAL)

    @allure.step("Номер заказа из модалки")
    def modal_order_number(self) -> str:
        txt = self.get_text(self.MODAL_ORDER_NUMBER)
        return txt.strip().lstrip("#").replace(" ", "")

    @allure.step("Закрываем модалку заказа")
    def close_modal(self):
        self.click(self.MODAL_CLOSE_BUTTON)

    @allure.step("Номера заказов в ленте")
    def feed_numbers(self) -> list[str]:
        nodes = self.driver.find_elements(*self.FEED_ORDER_NUMBERS)
        return [n.text.strip().lstrip("#") for n in nodes if n.text.strip()]

    @allure.step("Счётчик «Выполнено за всё время»")
    def total_done(self) -> int:
        txt = self.get_text(self.TOTAL_DONE)
        return int(txt)

    @allure.step("Счётчик «Выполнено за сегодня»")
    def today_done(self) -> int:
        txt = self.get_text(self.TODAY_DONE)
        return int(txt)

    @allure.step("Номера заказов в блоке «В работе»")
    def in_progress_numbers(self) -> list[str]:
        nodes = self.driver.find_elements(*self.IN_PROGRESS_NUMBERS)
        return [n.text.strip().lstrip("#") for n in nodes if n.text.strip()]

    @allure.step("Страница История заказов открыта?")
    def is_page_feed_title_visible(self):
        return self.is_visible(self.FEED_TITLE)

    @allure.step("Ждем пока модалка заказа закроется")
    def wait_till_order_modal_is_closed(self):
        return self.wait_invisible(self.ORDER_MODAL, timeout=10)

    @allure.step("Модалка заказа открыта?")
    def is_order_modal_visible(self):
        return self.is_visible(self.ORDER_MODAL)
