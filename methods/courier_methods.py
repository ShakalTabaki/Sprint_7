import requests
from url import Urls


class CourierMethods:

    @staticmethod
    def create_courier(payload):
        url = Urls.CREATE_COURIER_ENDPOINT
        return requests.post(url, json=payload)

    @staticmethod
    def login_courier(payload):
        url = Urls.LOGIN_ENDPOINT
        return requests.post(url, json=payload)