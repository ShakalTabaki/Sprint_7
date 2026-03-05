import allure
import pytest
from methods.order_methods import OrderMethods
from data.order_data import ORDER_DATA


class TestCreateOrder:

    @allure.title("Создание заказа с разными цветами возвращает 201")
    @allure.title("В ответе на создание заказа возвращается track")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors(self, color):
        payload = ORDER_DATA.copy()
        payload["color"] = color

        response = OrderMethods.create_order(payload)

        assert response.status_code == 201
        assert "track" in response.json()
