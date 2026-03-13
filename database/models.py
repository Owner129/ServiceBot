class User:

    id: int
    telegram_id: int
    name: str
    phone: str


class Service:

    id: int
    name: str
    price: float


class Booking:

    id: int
    user_id: int
    service_id: int
    date: str
    time: str