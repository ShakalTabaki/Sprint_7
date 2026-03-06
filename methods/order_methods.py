import allure
import requests
from url import Urls


class OrderMethods:

    @staticmethod
    @allure.step("Создание заказа")
    def create_order(payload):
        url = Urls.ORDER_ENDPOINT
        return requests.post(url, json=payload)

    @staticmethod
    @allure.step("Получение списка заказов")
    def get_orders_list():
        url = Urls.ORDER_ENDPOINT
        return requests.get(url)