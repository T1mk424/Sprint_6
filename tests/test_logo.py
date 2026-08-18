import allure
from data.test_data import URLs

@allure.epic("Навигация")
@allure.feature("Логотипы")
class TestLogo:
    
    @allure.title("Переход на главную страницу по клику на логотип 'Самокат'")
    @allure.description("Проверка, что клик по логотипу Самоката ведёт на главную страницу")
    def test_scooter_logo_redirect(self, home_page):
        
        home_page.click_scooter_logo()
        
        home_page.wait_for_page_load()
        
        assert home_page.get_current_url() == URLs.SCOOTER_MAIN_URL, \
            f"Ожидался URL '{URLs.SCOOTER_MAIN_URL}', получен '{home_page.get_current_url()}'"
    
    @allure.title("Переход на Дзен по клику на логотип 'Яндекс'")
    @allure.description("Проверка, что клик по логотипу Яндекса ведёт на главную страницу Дзена в новом окне")
    def test_yandex_logo_redirect(self, home_page):
        initial_windows_count = home_page.get_window_handles_count()
        
        home_page.click_yandex_logo()
        
        new_windows_count = home_page.get_window_handles_count()
        assert new_windows_count > initial_windows_count, "Новое окно не открылось"
        
        home_page.switch_to_new_window()
        
        home_page.wait_for_page_load()
        
        current_url = home_page.get_current_url()
        assert "dzen.ru" in current_url.lower(), f"URL не содержит 'dzen.ru': {current_url}"
        
        home_page.close_current_window()
        home_page.switch_to_main_window()