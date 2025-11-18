from .constants import BASE_URL


class OrderEndpoint:
    LIST: str = f"{BASE_URL}/api/orders/all"
    LIST_USER_ORDERS: str = f"{BASE_URL}/api/orders"
    CREATE: str = f"{BASE_URL}/api/orders"
