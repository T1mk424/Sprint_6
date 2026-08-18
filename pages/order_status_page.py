from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import allure

class OrderStatusPage(BasePage):
    TRACK_NUMBER = (By.XPATH, "//p[contains(@class, 'Track_Number__3KzR7')]")
    STATUS_CONTAINER = (By.XPATH, "//div[contains(@class, 'Track_Status__2tExX')]")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Получение номера заказа")
    def get_track_number(self):
        element = self.wait_for_element_visible(self.TRACK_NUMBER)
        return element.text
    
    @allure.step("Проверка статуса заказа")
    def is_order_status_displayed(self):
        return self.is_element_visible(self.STATUS_CONTAINER)