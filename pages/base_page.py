from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def wait_for_element_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_element_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click_with_scroll(self, element):
        self.scroll_to_element(element)
        self.wait.until(EC.element_to_be_clickable(element))
        element.click()

    @allure.step("Клик по элементу через JavaScript")
    def click_by_js(self, element):
        self.driver.execute_script("arguments[0].click();", element)

    def is_element_visible(self, locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()
        except TimeoutException:
            return False

    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Ожидание загрузки страницы")
    def wait_for_page_load(self, timeout=10):
        self.wait.until(lambda driver: driver.execute_script("return document.readyState") == "complete")

    @allure.step("Ожидание загрузки страницы")
    def wait_for_page_load(self, timeout=10):
        self.wait.until(lambda driver: driver.execute_script("return document.readyState") == "complete")

    @allure.step("Получение списка элементов по локатору")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Получение количества открытых окон")
    def get_window_handles_count(self):
        return len(self.driver.window_handles)

    @allure.step("Переключение на последнее открытое окно")
    def switch_to_new_window(self):
        handles = self.driver.window_handles
        if len(handles) > 1:
            self.driver.switch_to.window(handles[-1])
        return self

    @allure.step("Закрытие текущего окна")
    def close_current_window(self):
        self.driver.close()
        return self

    @allure.step("Переключение на главное окно")
    def switch_to_main_window(self):
        self.driver.switch_to.window(self.driver.window_handles[0])
        return self

    @allure.step("Получение элемента по индексу из списка")
    def get_element_by_index(self, locator, index):
        elements = self.find_elements(locator)
        if index < len(elements):
            return elements[index]
        return None