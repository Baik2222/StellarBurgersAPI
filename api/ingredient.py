import allure
import requests
from requests import Response

from core.endpoints import IngredientEndpoint


class IngredientAPI:

    @allure.step("Получение списка ингредиентов")
    def list(self) -> Response:
        return requests.get(IngredientEndpoint.LIST)
