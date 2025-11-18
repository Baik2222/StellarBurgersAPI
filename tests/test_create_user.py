import allure
import pytest

from api.user import UserAPI
from core.data import UserAPIExpectedMsg, UserFieldData
from core.utils import get_random_email, generate_random_string


@allure.suite("Создание пользователя")
class TestUser:

    @allure.title("Создание нового пользователя")
    def test_create_user(self):
        user_api = UserAPI()

        response = user_api.create(
            email=get_random_email(),
            password=generate_random_string(12),
            name=generate_random_string(12)
        )

        data = response.json()

        assert response.status_code == 200, f"Ожидается 200, получен {response.status_code}"
        assert data.get("success") is True

    @allure.title("Создание пользователя, который уже зарегистрирован в системе")
    def test_create_already_exists_user(self):
        user_api = UserAPI()

        user_data = {
            "email": get_random_email(),
            "password": generate_random_string(12),
            "name": generate_random_string(12),
        }

        user_api.create(**user_data)  # first_time_response
        second_time_response = user_api.create(**user_data)

        data = second_time_response.json()

        assert second_time_response.status_code == 403, f"Ожидается 403, получен {second_time_response.status_code}"
        assert data.get("success") is False
        assert data.get("message") == UserAPIExpectedMsg.USER_ALREADY_EXISTS

    @allure.title("Создание пользователя без обязательных полей")
    @pytest.mark.parametrize("case, email, password, name", UserFieldData.MISSING_FIELDS)
    def test_create_user_without_required_fields(self, case, email, password, name):
        user_api = UserAPI()

        response = user_api.create(email=email, password=password, name=name)
        data = response.json()

        assert response.status_code == 403, f"Ожидается 403, получен {response.status_code} | case: {case}"
        assert data.get("success") is False
        assert data.get("message") == UserAPIExpectedMsg.REQUIRED_FIELDS
