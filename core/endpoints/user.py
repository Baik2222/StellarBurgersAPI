from .constants import BASE_URL


class UserEndpoint:
    CREATE: str = f"{BASE_URL}/api/auth/register"
    LOGIN: str = f"{BASE_URL}/api/auth/login"
    GET: str = f"{BASE_URL}/api/auth/user"
