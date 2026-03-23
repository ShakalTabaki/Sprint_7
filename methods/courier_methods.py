import allure
import requests
from url import Urls


class CourierMethods:

    @staticmethod
    @allure.step("Создание курьера")
    def create_courier(payload):
        url = Urls.CREATE_COURIER_ENDPOINT
        return requests.post(url, json=payload)

    @staticmethod
    @allure.step("Логин курьера")
    def login_courier(payload):
        url = Urls.LOGIN_ENDPOINT
        return requests.post(url, json=payload)
    
    @staticmethod
    @allure.step("Удаление курьера")
    def delete_courier(courier_id):
        return requests.delete(f"{Urls.CREATE_COURIER_ENDPOINT}/{courier_id}")
