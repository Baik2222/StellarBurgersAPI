import allure
import requests
from requests import Response

from core.endpoints import OrderEndpoint


class OrderAPI:

    @allure.step("Создание заказа")
    def create(self, ingredients, token=None) -> Response:
        return requests.post(
            OrderEndpoint.CREATE,
            json={"ingredients": ingredients},
            headers={"Authorization": token}
        )
