from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class HomePage(BasePage):
    TOP_ORDER_BUTTON = (By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and contains(text(), 'Заказать')]")
    BOTTOM_ORDER_BUTTON = (By.XPATH, "(//button[contains(@class, 'Button_Button__ra12g') and contains(text(), 'Заказать')])[2]")
    ORDER_BUTTONS = (By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and contains(text(), 'Заказать')]")
    
    ACCORDION_ITEM = (By.XPATH, "//div[contains(@class, 'accordion__item')]")
    ACCORDION_BUTTON = (By.XPATH, "//div[contains(@class, 'accordion__button')]")
    ACCORDION_PANEL = (By.XPATH, "//div[contains(@class, 'accordion__panel')]")
    
    SCOOTER_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter__3lsAR')]")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex__3TSOI')]")

    def __init__(self, driver):
        super().__init__(driver)
        self.wait_for_page_load()

    @allure.step("Клик по кнопке 'Заказать' вверху страницы")
    def click_top_order_button(self):
        element = self.wait_for_element_clickable(self.TOP_ORDER_BUTTON)
        element.click()
        return self

    @allure.step("Клик по кнопке 'Заказать' внизу страницы")
    def click_bottom_order_button(self):
        element = self.get_element_by_index(self.ALL_ORDER_BUTTONS, 1)
        self.click_with_scroll(element)
        return self

    @allure.step("Клик по вопросу в аккордеоне с индексом {index}")
    def click_accordion_question(self, index):
        buttons = self.find_elements(self.ACCORDION_BUTTONS)
        if index < len(buttons):
            self.click_with_scroll(buttons[index])
        return self

    @allure.step("Получение текста ответа из аккордеона с индексом {index}")
    def get_accordion_answer_text(self, index):
        panels = self.find_elements(self.ACCORDION_PANELS)
        if index < len(panels):
            # Используем сохраненный локатор для проверки видимости
            panel_locator = (By.XPATH, f"({self.ACCORDION_PANELS[1]})[{index + 1}]")
            self.wait_for_element_visible(panel_locator)
            return panels[index].text
        return ""

    @allure.step("Проверка, что ответ в аккордеоне виден с индексом {index}")
    def is_accordion_answer_visible(self, index):
        panels = self.find_elements(self.ACCORDION_PANELS)
        if index < len(panels):
            return panels[index].is_displayed()
        return False

    @allure.step("Получение всех вопросов из аккордеона")
    def get_all_question_texts(self):
        buttons = self.find_elements(self.ACCORDION_BUTTONS)
        return [button.text for button in buttons]

    @allure.step("Клик по логотипу 'Самокат'")
    def click_scooter_logo(self):
        element = self.wait_for_element_clickable(self.SCOOTER_LOGO)
        element.click()
        return self

    @allure.step("Клик по логотипу 'Яндекс'")
    def click_yandex_logo(self):
        element = self.wait_for_element_clickable(self.YANDEX_LOGO)
        element.click()
        return self