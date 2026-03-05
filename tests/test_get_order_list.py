import allure
from methods.order_methods import OrderMethods


class TestGetOrdersList:

    @allure.title("Запрос списка заказов возвращает статус 200")
    def test_get_orders_status_code(self):
        response = OrderMethods.get_orders_list()

        assert response.status_code == 200

    def test_get_orders_contains_list(self):
        response = OrderMethods.get_orders_list()

        assert "orders" in response.json()