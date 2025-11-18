import allure

from api.order import OrderAPI
from core.data import IngredientAPIExpectedMsg


@allure.suite("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа авторизованным пользователем и c ингредиентами")
    def test_create_order_by_authorized_user_and_with_ingredients_success(self, fake_user, ingredients_list):
        order_api = OrderAPI()

        response = order_api.create(ingredients_list[:2], fake_user.get("token"))
        data = response.json()

        assert response.status_code == 200, f"Ожидается 200, получен {response.status_code}"
        assert data.get("success") is True

    @allure.title("Создание заказа не авторизованным пользователем и c ингредиентами")
    def test_create_order_by_unauthorized_user_and_with_ingredients_success(self, ingredients_list):
        order_api = OrderAPI()

        response = order_api.create(ingredients_list[:2], token=None)
        data = response.json()

        assert response.status_code == 200, f"Ожидается 200, получен {response.status_code}"
        assert data.get("success") is True

    @allure.title("Создание заказа авторизованным пользователем и без ингредиентов")
    def test_create_order_by_authorized_user_and_without_ingredients_fail(self, fake_user):
        order_api = OrderAPI()

        response = order_api.create([], fake_user.get("token"))
        data = response.json()

        assert response.status_code == 400, f"Ожидается 400, получен {response.status_code}"
        assert data.get("success") is False
        assert data.get("message") == IngredientAPIExpectedMsg.ID_MUST_BE_PROVIDED

    @allure.title("Создание заказа не авторизованным пользователем и без ингредиентов")
    def test_create_order_by_unauthorized_user_and_without_ingredients_fail(self):
        order_api = OrderAPI()

        response = order_api.create([], token=None)
        data = response.json()

        assert response.status_code == 400, f"Ожидается 400, получен {response.status_code}"
        assert data.get("success") is False
        assert data.get("message") == IngredientAPIExpectedMsg.ID_MUST_BE_PROVIDED

    @allure.title("Создание заказа авторизованным пользователем с неверным хешем ингредиентов")
    def test_create_order_by_authorized_user_with_invalid_hashes_fail(self, fake_user):
        order_api = OrderAPI()

        response = order_api.create(["rand_hash_1234", "rand_hash_4321"], fake_user.get("token"))

        assert response.status_code == 500, f"Ожидается 500, получен {response.status_code}"
