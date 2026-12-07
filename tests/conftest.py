

import pytest


@pytest.fixture
def raw_order():
    return {
            "order_id": 1072,
            "status": "paid",
            "tags": "promo, free, sql, python",
            "customer": {"customer_id": 72, "name": "Alex Scot", "country": "PL", "email": "Alex.scot@gmail.com"},
            "items": [
                {"sku": "BOOK", "quantity": 2, "unit_price": "47"},
                {"sku": "COURSE", "quantity": 1, "unit_price": "127.77"},
                {"sku": "TEMPLATE", "quantity": 5, "unit_price": "0.99"},
            ]
        }


@pytest.fixture
def invalid_orders():
    return [
        {
        "order_id": None,
        "status": "paid",
        "tags": "promo, free, sql, python",
        "customer": {"customer_id": 72, "name": "Alex Scot", "country": "PL", "email": "Alex.scot@gmail.com"},
        "items": [
            {"sku": "BOOK", "quantity": 2, "unit_price": "47"},
            {"sku": "COURSE", "quantity": 1, "unit_price": "127.77"},
            {"sku": "TEMPLATE", "quantity": 5, "unit_price": "0.99"},
        ]
    },
        {
        "order_id": 1011,
        "status": "new",
        "tags": "promo, free, sql, python",
        "customer": {"customer_id": "abc", "name": "Alex Scot", "country": "PL", "email": "Alex.scot@gmail.com"},
        "items": [
            {"sku": "BOOK", "quantity": 2, "unit_price": "47"},
            {"sku": "COURSE", "quantity": 1, "unit_price": "127.77"},
            {"sku": "TEMPLATE", "quantity": 5, "unit_price": "0.99"},
        ]
        }
]
