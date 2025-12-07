import allure

from api.user import UserAPI
from core.data import UserAPIExpectedMsg
from core.utils import get_random_email, generate_random_string


@allure.suite("Авторизация пользователя")
class TestUserAuthorization:

    @allure.title("Авторизация существующего пользователя")
    def test_auth_user_with_valid_data_success(self, fake_user):
        user_api = UserAPI()

        response = user_api.login(
            email=fake_user.get("email"),
            password=fake_user.get("password"),
        )
        data = response.json()

        assert response.status_code == 200, f"Ожидается 200, получен {response.status_code}"
        assert data.get("success") is True

    @allure.title("Авторизация пользователя с неверным логином и паролем")
    def test_auth_user_with_invalid_data_fail(self):
        user_api = UserAPI()

        response = user_api.login(
            email=get_random_email(),
            password=generate_random_string(12)
        )
        data = response.json()

        assert response.status_code == 401, f"Ожидается 401, получен {response.status_code}"
        assert data.get("success") is False
        assert data.get("message") == UserAPIExpectedMsg.INVALID_EMAIL_OR_PASSWORD
