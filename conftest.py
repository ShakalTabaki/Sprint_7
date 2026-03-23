import pytest
from methods.courier_methods import CourierMethods
from generators import generate_courier_payload


@pytest.fixture
def courier():
    payload = generate_courier_payload()

    CourierMethods.create_courier(payload)

    login_data = {
        "login": payload["login"],
        "password": payload["password"]
    }

    login_response = CourierMethods.login_courier(login_data)
    courier_id = login_response.json()["id"]

    yield payload

    CourierMethods.delete_courier(courier_id)