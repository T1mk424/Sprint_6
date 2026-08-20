from pages.base_page import BasePage
from locators.order_status_page_locators import OrderStatusPageLocators
import allure


class OrderStatusPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Получение номера заказа")
    def get_track_number(self):
        element = self.wait_for_element_visible(OrderStatusPageLocators.TRACK_NUMBER)
        return element.text

    @allure.step("Проверка статуса заказа")
    def is_order_status_displayed(self):
        return self.is_element_visible(OrderStatusPageLocators.STATUS_CONTAINER)
