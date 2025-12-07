from dataclasses import dataclass


@dataclass(frozen=True)
class UserFieldData:
    EMAIL: str = "ivanivanov@yandex.ru"
    PASSWORD: str = "SoStrong123"
    NAME: str = "Ivan Ivanov"

    MISSING_FIELDS: tuple[tuple[str, str, str, str]] = (
        ("Отсуствуют все", "", "", ""),
        ("Отсуствует email", "", PASSWORD, NAME),
        ("Отсуствует password", EMAIL, "", NAME),
        ("Отсуствует name", EMAIL, PASSWORD, "")
    )
