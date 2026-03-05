import requests
from url import BASE_URL
from generators import generate_courier_payload


def register_new_courier_and_return_login_password():
    login_pass = []

    payload = generate_courier_payload()

    response = requests.post(
        f"{BASE_URL}courier",
        json=payload
    )

    if response.status_code == 201:
        login_pass.append(payload["login"])
        login_pass.append(payload["password"])
        login_pass.append(payload["firstName"])

    return login_pass