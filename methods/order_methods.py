import requests
from url import Urls


class OrderMethods:

    @staticmethod
    def create_order(payload):
        url = Urls.ORDER_ENDPOINT
        return requests.post(url, json=payload)

    @staticmethod
    def get_orders_list():
        url = Urls.ORDER_ENDPOINT
        return requests.get(url)