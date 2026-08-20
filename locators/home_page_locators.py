from selenium.webdriver.common.by import By


class HomePageLocators:
    TOP_ORDER_BUTTON = (By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and contains(text(), 'Заказать')]")
    BOTTOM_ORDER_BUTTON = (By.XPATH, "(//button[contains(@class, 'Button_Button__ra12g') and contains(text(), 'Заказать')])[2]")
    ORDER_BUTTONS = (By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and contains(text(), 'Заказать')]")

    ACCORDION_ITEM = (By.XPATH, "//div[contains(@class, 'accordion__item')]")
    ACCORDION_BUTTON = (By.XPATH, "//div[contains(@class, 'accordion__button')]")
    ACCORDION_PANEL = (By.XPATH, "//div[contains(@class, 'accordion__panel')]")

    SCOOTER_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter__3lsAR')]")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex__3TSOI')]")
