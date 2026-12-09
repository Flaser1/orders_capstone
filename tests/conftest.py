import pytest
from app import Order
import logging


@pytest.fixture
def raw_order():
    return {
        "order_id": 1072,
        "status": "paid",
        "tags": "promo, free, sql, python",
        "customer": {
            "customer_id": 72,
            "name": "Alex Scot",
            "country": "PL",
            "email": "Alex.scot@gmail.com",
        },
        "items": [
            {"sku": "BOOK", "quantity": 2, "unit_price": "47"},
            {"sku": "COURSE", "quantity": 1, "unit_price": "127.77"},
            {"sku": "TEMPLATE", "quantity": 5, "unit_price": "0.99"},
        ],
    }


@pytest.fixture
def raw_orders():
    return [
        {
            "order_id": 1072,
            "status": "paid",
            "tags": "promo, free, sql, python",
            "customer": {
                "customer_id": 72,
                "name": "Alex Scot",
                "country": "PL",
                "email": "Alex.scot@gmail.com",
            },
            "items": [
                {"sku": "BOOK", "quantity": 2, "unit_price": "47"},
                {"sku": "COURSE", "quantity": 1, "unit_price": "127.77"},
                {"sku": "TEMPLATE", "quantity": 5, "unit_price": "0.99"},
            ],
        },
        {
            "order_id": 1067,
            "status": "pending",
            "tags": "promo, free, sql, python",
            "customer": {
                "customer_id": 67,
                "name": "Alex Scot",
                "country": "PL",
                "email": "Alex.scot@gmail.com",
            },
            "items": [
                {"sku": "BOOK", "quantity": 2, "unit_price": "47"},
                {"sku": "COURSE", "quantity": 1, "unit_price": "127.77"},
                {"sku": "TEMPLATE", "quantity": 5, "unit_price": "0.99"},
            ],
        },
        {
            "order_id": 1001,
            "status": "cancelled",
            "tags": "promo, free, sql, python",
            "customer": {
                "customer_id": 1,
                "name": "Alex Scot",
                "country": "PL",
                "email": "Alex.scot@gmail.com",
            },
            "items": [
                {"sku": "BOOK", "quantity": 1, "unit_price": "47"},
                {"sku": "COURSE", "quantity": 1, "unit_price": "127.77"},
                {"sku": "TEMPLATE", "quantity": 1, "unit_price": "0.99"},
            ],
        },
    ]


@pytest.fixture
def invalid_orders():
    return [
        {
            "order_id": None,
            "status": "paid",
            "tags": "promo, free, sql, python",
            "customer": {
                "customer_id": 72,
                "name": "Alex Scot",
                "country": "PL",
                "email": "Alex.scot@gmail.com",
            },
            "items": [
                {"sku": "BOOK", "quantity": 2, "unit_price": "47"},
                {"sku": "COURSE", "quantity": 1, "unit_price": "127.77"},
                {"sku": "TEMPLATE", "quantity": 5, "unit_price": "0.99"},
            ],
        },
        {
            "order_id": 1011,
            "status": "new",
            "tags": "promo, free, sql, python",
            "customer": {
                "customer_id": 12,
                "name": "Alex Scot",
                "country": "PL",
                "email": "Alex.scot@gmail.com",
            },
            "items": [
                {"sku": "BOOK", "quantity": 2, "unit_price": "47"},
                {"sku": "COURSE", "quantity": 1, "unit_price": "127.77"},
                {"sku": "TEMPLATE", "quantity": 5, "unit_price": "0.99"},
            ],
        },
    ]


@pytest.fixture
def valid_env(tmp_path):
    def write(**overwrites):
        values = {
            "REPORT_COUNTRIES": "PL,DE,UNKNOWN",
            "HIGH_VALUE_THRESHOLD_GROSZE": "10000",
            "LOG_LEVEL": "WARNING",
            "ALLOWED_COUNTRIES": "PL,DE,FR,ES,UNKNOWN",
        }
        values.update(overwrites)
        env_file = tmp_path / ".env"
        env_file.write_text(
            "\n".join(f"{key}={value}" for key, value in values.items()) + "\n",
            encoding="utf-8",
        )
        return env_file

    return write


@pytest.fixture
def allowed_countries():
    return {"PL", "DE", "FR", "ES", "UNKNOWN"}


@pytest.fixture(autouse=True)
def clean_config_env(monkeypatch):
    for key in (
        "REPORT_COUNTRIES",
        "HIGH_VALUE_THRESHOLD_GROSZE",
        "LOG_LEVEL",
        "ALLOWED_COUNTRIES",
    ):
        monkeypatch.delenv(key, raising=False)


@pytest.fixture
def main_env(monkeypatch):
    monkeypatch.setenv("REPORT_COUNTRIES", "PL,DE,UNKNOWN")
    monkeypatch.setenv("HIGH_VALUE_THRESHOLD_GROSZE", "10000")
    monkeypatch.setenv("LOG_LEVEL", "WARNING")
    monkeypatch.setenv("ALLOWED_COUNTRIES", "PL,DE,FR,ES,UNKNOWN")


@pytest.fixture
def make_order():
    def _make_order(**overrides):
        data = {
            "order_id": 1047,
            "customer_id": 72,
            "customer_name": "Stach Wazowski",
            "email": "stachu.waza@gmail.com",
            "country": "DE",
            "status": "paid",
            "items": [{"sku": "BOOK", "quantity": 1, "unit_price": "10"}],
            "tags": ("promo", "sql"),
        }
        data.update(overrides)
        return Order(**data)

    return _make_order


@pytest.fixture
def restore_root_logger():
    root = logging.getLogger()
    old_level = root.level
    old_handlers = root.handlers[:]
    yield
    root.handlers[:] = old_handlers
    root.setLevel(old_level)
