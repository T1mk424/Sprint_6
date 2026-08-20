from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from locators.home_page_locators import HomePageLocators
import allure


class HomePage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.wait_for_page_load()

    @allure.step("Клик по кнопке 'Заказать' вверху страницы")
    def click_top_order_button(self):
        element = self.wait_for_element_clickable(HomePageLocators.TOP_ORDER_BUTTON)
        element.click()

    @allure.step("Клик по кнопке 'Заказать' внизу страницы")
    def click_bottom_order_button(self):
        element = self.get_element_by_index(HomePageLocators.ORDER_BUTTONS, 1)
        self.click_with_scroll(element)

    @allure.step("Клик по вопросу в аккордеоне с индексом {index}")
    def click_accordion_question(self, index):
        buttons = self.find_elements(HomePageLocators.ACCORDION_BUTTON)
        if index < len(buttons):
            self.click_with_scroll(buttons[index])

    @allure.step("Получение текста ответа из аккордеона с индексом {index}")
    def get_accordion_answer_text(self, index):
        panels = self.find_elements(HomePageLocators.ACCORDION_PANEL)
        if index < len(panels):
            panel_locator = (By.XPATH, f"({HomePageLocators.ACCORDION_PANEL[1]})[{index + 1}]")
            self.wait_for_element_visible(panel_locator)
            return panels[index].text
        return ""

    @allure.step("Проверка, что ответ в аккордеоне виден с индексом {index}")
    def is_accordion_answer_visible(self, index):
        panels = self.find_elements(HomePageLocators.ACCORDION_PANEL)
        if index < len(panels):
            return panels[index].is_displayed()
        return False

    @allure.step("Получение всех вопросов из аккордеона")
    def get_all_question_texts(self):
        buttons = self.find_elements(HomePageLocators.ACCORDION_BUTTON)
        return [button.text for button in buttons]

    @allure.step("Клик по логотипу 'Самокат'")
    def click_scooter_logo(self):
        element = self.wait_for_element_clickable(HomePageLocators.SCOOTER_LOGO)
        element.click()

    @allure.step("Клик по логотипу 'Яндекс'")
    def click_yandex_logo(self):
        element = self.wait_for_element_clickable(HomePageLocators.YANDEX_LOGO)
        element.click()
