from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
import allure

class OrderPage(BasePage):
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    
    DELIVERY_DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD_DROPDOWN = (By.XPATH, "//div[@class='Dropdown-control']")
    RENTAL_PERIOD_OPTION = (By.XPATH, "//div[contains(@class, 'Dropdown-option')]")
    COLOR_BLACK = (By.ID, "black")
    COLOR_GREY = (By.ID, "grey")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//button[contains(@class, 'Button_Middle__1CSJM') and text()='Заказать']")
    CONFIRM_BUTTON = (By.XPATH, "//button[text()='Да']")
    
    SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader__3FDaJ') and text()='Заказ оформлен']")

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Заполнение имени: {name}")
    def set_name(self, name):
        element = self.wait_for_element_clickable(self.NAME_INPUT)
        element.send_keys(name)
        return self

    @allure.step("Заполнение фамилии: {surname}")
    def set_surname(self, surname):
        element = self.wait_for_element_clickable(self.SURNAME_INPUT)
        element.send_keys(surname)
        return self

    @allure.step("Заполнение адреса: {address}")
    def set_address(self, address):
        element = self.wait_for_element_clickable(self.ADDRESS_INPUT)
        element.send_keys(address)
        return self

    @allure.step("Выбор станции метро: {metro_station}")
    def set_metro_station(self, metro_station):
        element = self.wait_for_element_clickable(self.METRO_INPUT)
        element.send_keys(metro_station)
        element.send_keys(Keys.ARROW_DOWN)
        element.send_keys(Keys.ENTER)
        return self

    @allure.step("Заполнение телефона: {phone}")
    def set_phone(self, phone):
        element = self.wait_for_element_clickable(self.PHONE_INPUT)
        element.send_keys(phone)
        return self

    @allure.step("Клик по кнопке 'Далее'")
    def click_next(self):
        element = self.wait_for_element_clickable(self.NEXT_BUTTON)
        element.click()
        return self

    @allure.step("Заполнение даты доставки: {date}")
    def set_delivery_date(self, date):
        element = self.wait_for_element_clickable(self.DELIVERY_DATE_INPUT)
        element.send_keys(date)
        element.send_keys(Keys.ENTER)
        return self

    @allure.step("Выбор срока аренды: {period}")
    def set_rental_period(self, period):
        dropdown = self.wait_for_element_clickable(self.RENTAL_PERIOD_DROPDOWN)
        dropdown.click()
        
        options = self.wait.until(
            lambda driver: driver.find_elements(*self.RENTAL_PERIOD_OPTION)
        )
        for option in options:
            if period in option.text:
                option.click()
                break
        return self

    @allure.step("Выбор цвета самоката: {color}")
    def set_scooter_color(self, color):
        if color.lower() == "black":
            element = self.wait_for_element_clickable(self.COLOR_BLACK)
        else:
            element = self.wait_for_element_clickable(self.COLOR_GREY)
        element.click()
        return self

    @allure.step("Добавление комментария: {comment}")
    def set_comment(self, comment):
        element = self.wait_for_element_clickable(self.COMMENT_INPUT)
        element.send_keys(comment)
        return self

    @allure.step("Клик по кнопке 'Заказать' на второй странице")
    def click_order_button(self):
        element = self.wait_for_element_clickable(self.ORDER_BUTTON)
        self.click_with_scroll(element)
        return self

    @allure.step("Подтверждение заказа")
    def confirm_order(self):
        element = self.wait_for_element_clickable(self.CONFIRM_BUTTON)
        element.click()
        return self

    @allure.step("Проверка отображения сообщения об успешном заказе")
    def is_order_successful(self):
        return self.is_element_visible(self.SUCCESS_MESSAGE)

    @allure.step("Полное оформление заказа с данными {order_data}")
    def complete_order(self, order_data):
        """Метод для полного оформления заказа"""
        self.set_name(order_data['name'])
        self.set_surname(order_data['surname'])
        self.set_address(order_data['address'])
        self.set_metro_station(order_data['metro'])
        self.set_phone(order_data['phone'])
        self.click_next()
        
        self.set_delivery_date(order_data['delivery_date'])
        self.set_rental_period(order_data['rental_period'])
        self.set_scooter_color(order_data['color'])
        self.set_comment(order_data['comment'])
        self.click_order_button()
        self.confirm_order()
        
        return self