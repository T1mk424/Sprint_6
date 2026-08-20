from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
import allure


class OrderPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Заполнение имени: {name}")
    def set_name(self, name):
        element = self.wait_for_element_clickable(OrderPageLocators.NAME_INPUT)
        element.send_keys(name)

    @allure.step("Заполнение фамилии: {surname}")
    def set_surname(self, surname):
        element = self.wait_for_element_clickable(OrderPageLocators.SURNAME_INPUT)
        element.send_keys(surname)

    @allure.step("Заполнение адреса: {address}")
    def set_address(self, address):
        element = self.wait_for_element_clickable(OrderPageLocators.ADDRESS_INPUT)
        element.send_keys(address)

    @allure.step("Выбор станции метро: {metro_station}")
    def set_metro_station(self, metro_station):
        element = self.wait_for_element_clickable(OrderPageLocators.METRO_INPUT)
        element.send_keys(metro_station)
        element.send_keys(Keys.ARROW_DOWN)
        element.send_keys(Keys.ENTER)

    @allure.step("Заполнение телефона: {phone}")
    def set_phone(self, phone):
        element = self.wait_for_element_clickable(OrderPageLocators.PHONE_INPUT)
        element.send_keys(phone)

    @allure.step("Клик по кнопке 'Далее'")
    def click_next(self):
        element = self.wait_for_element_clickable(OrderPageLocators.NEXT_BUTTON)
        element.click()

    @allure.step("Заполнение даты доставки: {date}")
    def set_delivery_date(self, date):
        element = self.wait_for_element_clickable(OrderPageLocators.DELIVERY_DATE_INPUT)
        element.send_keys(date)
        element.send_keys(Keys.ENTER)

    @allure.step("Выбор срока аренды: {period}")
    def set_rental_period(self, period):
        dropdown = self.wait_for_element_clickable(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        dropdown.click()

        options = self.wait.until(
            lambda driver: driver.find_elements(*OrderPageLocators.RENTAL_PERIOD_OPTION)
        )
        for option in options:
            if period in option.text:
                option.click()
                break

    @allure.step("Выбор цвета самоката: {color}")
    def set_scooter_color(self, color):
        if color.lower() == "black":
            element = self.wait_for_element_clickable(OrderPageLocators.COLOR_BLACK)
        else:
            element = self.wait_for_element_clickable(OrderPageLocators.COLOR_GREY)
        element.click()

    @allure.step("Добавление комментария: {comment}")
    def set_comment(self, comment):
        element = self.wait_for_element_clickable(OrderPageLocators.COMMENT_INPUT)
        element.send_keys(comment)

    @allure.step("Клик по кнопке 'Заказать' на второй странице")
    def click_order_button(self):
        element = self.wait_for_element_clickable(OrderPageLocators.ORDER_BUTTON)
        self.click_with_scroll(element)

    @allure.step("Подтверждение заказа")
    def confirm_order(self):
        element = self.wait_for_element_clickable(OrderPageLocators.CONFIRM_BUTTON)
        element.click()

    @allure.step("Проверка отображения сообщения об успешном заказе")
    def is_order_successful(self):
        return self.is_element_visible(OrderPageLocators.SUCCESS_MESSAGE)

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
