import allure
from methods.courier_methods import CourierMethods
from generators import generate_courier_payload


class TestLoginCourier:

    @allure.title("Успешный логин возвращает статус 200")
    @allure.title("При успешном логине возвращается id курьера")
    def test_login_status_code(self):
        payload = generate_courier_payload()
        CourierMethods.create_courier(payload)

        login_data = {
            "login": payload["login"],
            "password": payload["password"]
        }

        response = CourierMethods.login_courier(login_data)

        assert response.status_code == 200
        assert "id" in response.json()


    @allure.title("Логин с неверным паролем возвращает 404")
    def test_login_wrong_password(self):
        payload = generate_courier_payload()
        CourierMethods.create_courier(payload)

        login_data = {
            "login": payload["login"],
            "password": "wrong"
        }

        response = CourierMethods.login_courier(login_data)

        assert response.status_code == 404