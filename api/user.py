import allure
import requests
from requests import Response

from core.endpoints import UserEndpoint


class UserAPI:

    @allure.step("Создание пользователя > email={email}, name={name}")
    def create(self, email, password, name) -> Response:
        return requests.post(UserEndpoint.CREATE, data=locals())

    @allure.step("Получение данных пользователя")
    def get(self, token) -> Response:
        return requests.get(
            UserEndpoint.GET,
            headers={"Authorization": token}
        )

    @allure.step("Авторизация пользователя > email={email}")
    def login(self, email, password) -> Response:
        return requests.post(UserEndpoint.LOGIN, data=locals())

    @allure.step("Удаление пользователя")
    def delete(self, token) -> Response:
        return requests.delete(
            UserEndpoint.GET,
            headers={"Authorization": token}
        )
