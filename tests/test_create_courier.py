import allure
from methods.courier_methods import CourierMethods
from generators import generate_courier_payload


class TestCreateCourier:

    @allure.title("Успешное создание курьера возвращает статус 201")
    @allure.title("В ответе при создании курьера возвращается {'ok': True}")
    def test_create_courier_status_code(self):
        payload = generate_courier_payload()
        response = CourierMethods.create_courier(payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

        login_data = {
            "login": payload["login"],
            "password": payload["password"]
        }

        login_response = CourierMethods.login_courier(login_data)
        courier_id = login_response.json()["id"]

        CourierMethods.delete_courier(courier_id)
        

    @allure.title("Нельзя создать дубликат курьера")
    def test_cannot_create_duplicate_courier(self):
        payload = generate_courier_payload()
        CourierMethods.create_courier(payload)

        response = CourierMethods.create_courier(payload)

        assert response.status_code == 409

        login_data = {
            "login": payload["login"],
            "password": payload["password"]
        }

        login_response = CourierMethods.login_courier(login_data)
        courier_id = login_response.json()["id"]

        CourierMethods.delete_courier(courier_id)

    @allure.title("Нельзя создать курьера без пароля")
    def test_create_courier_without_password(self):
        payload = generate_courier_payload()
        del payload["password"]

        response = CourierMethods.create_courier(payload)

        assert response.status_code == 400

        login_data = {
            "login": payload["login"],
            "password": payload["password"]
        }

        login_response = CourierMethods.login_courier(login_data)
        courier_id = login_response.json()["id"]

        CourierMethods.delete_courier(courier_id)