from selenium.webdriver.common.by import By


class OrderStatusPageLocators:
    TRACK_NUMBER = (By.XPATH, "//p[contains(@class, 'Track_Number__3KzR7')]")
    STATUS_CONTAINER = (By.XPATH, "//div[contains(@class, 'Track_Status__2tExX')]")
