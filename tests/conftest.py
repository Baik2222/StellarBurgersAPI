from typing import Any, Generator

import pytest

from api.ingredient import IngredientAPI
from api.user import UserAPI
from core.utils import get_random_email, generate_random_string


@pytest.fixture(scope="session")
def ingredients_list() -> list[int]:
    api = IngredientAPI()
    response = api.list()

    return [ingredient.get("_id") for ingredient in response.json().get("data")]


@pytest.fixture
def fake_user() -> Generator[dict[str, str], Any, None]:
    api = UserAPI()

    data = {
        "email": get_random_email(),
        "password": generate_random_string(12),
        "name": generate_random_string(12),
    }
    response = api.create(**data)
    data["token"] = response.json().get("accessToken")

    yield data

    api.delete(data.get("token"))
