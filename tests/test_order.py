import pytest
import allure
from data.test_data import OrderData

@allure.epic("Заказ самоката")
@allure.feature("Позитивный сценарий заказа")
class TestOrder:
    
    @allure.title("Оформление заказа через верхнюю кнопку")
    @allure.description("Проверка позитивного сценария заказа через кнопку вверху страницы")
    @pytest.mark.parametrize("order_data", 
        [OrderData.ORDER_1, OrderData.ORDER_2], 
        ids=["order_1", "order_2"]
    )
    def test_order_via_top_button(self, home_page, order_page, order_data):
        home_page.click_top_order_button()
        
        order_page.complete_order(order_data)
        
        assert order_page.is_order_successful(), "Заказ не был оформлен успешно"
    
    @allure.title("Оформление заказа через нижнюю кнопку")
    @allure.description("Проверка позитивного сценария заказа через кнопку внизу страницы")
    @pytest.mark.parametrize("order_data", 
        [OrderData.ORDER_1, OrderData.ORDER_2], 
        ids=["order_1", "order_2"]
    )
    def test_order_via_bottom_button(self, home_page, order_page, order_data):
        home_page.click_bottom_order_button()
        
        order_page.complete_order(order_data)
        
        assert order_page.is_order_successful(), "Заказ не был оформлен успешно"