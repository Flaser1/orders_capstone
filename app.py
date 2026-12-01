

from dataclasses import dataclass


PRODUCT_CATALOG = {
    "BOOK": ("Python Handbook", "book"),
    "COURSE": ("Python Course", "course"),
    "TEMPLATE": ("ETL Template", "template"),
}

RAW_ORDERS = [
    {
        "order_id": " 1001 ",
        "status": " PAID ",
        "tags": " Promo, SQL, promo ",
        "customer": {"customer_id": "1", "name": " Anna Kowalska ", "country": " pl ", "email": " ANNA@EXAMPLE.COM "},
        "items": [
            {"sku": " book ", "quantity": "2", "unit_price": "19,90"},
            {"sku": "TEMPLATE", "quantity": 1, "unit_price": "10.00"},
        ],
    },
    {
        "order_id": 1002,
        "status": "paid",
        "tags": "python, promo",
        "customer": {"customer_id": 2, "name": "Ben Schmidt", "country": "de", "email": None},
        "items": [
            {"sku": "COURSE", "quantity": 1, "unit_price": "120.00"},
            {"sku": "BOOK", "quantity": "1", "unit_price": "20"},
            {"sku": " book ", "quantity": 2, "unit_price": "15.00"},
        ],
    },
    {
        "order_id": "1003",
        "status": " Pending ",
        "customer": {"customer_id": 1, "name": "Anna Kowalska", "country": "PL", "email": "anna@example.com"},
        "items": [
            {"sku": "COURSE", "quantity": "1", "unit_price": "120"},
        ],
    },
    {
        "order_id": 1004,
        "status": "paid",
        "tags": None,
        "customer": {"customer_id": 3, "name": " Ola Lis ", "email": ""},
        "items": [
            {"sku": "BOOK", "quantity": "1", "unit_price": "0"},
        ],
    },
    {
        "order_id": "1005",
        "status": "cancelled",
        "tags": "",
        "customer": {"customer_id": 4, "name": "Camille Martin", "country": "FR", "email": "camille@example.com"},
        "items": [
            {"sku": "TEMPLATE", "quantity": 2, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1006,
        "status": "paid",
        "tags": "python",
        "customer": {"customer_id": 4, "name": "Camille Martin", "country": "fr", "email": "camille@example.com"},
        "items": [
            {"sku": "COURSE", "quantity": "2", "unit_price": "100"},
        ],
    },
    {
        "order_id": "1007",
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 5, "name": "Carlos Ruiz", "country": " es ", "email": ""},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "25"},
        ],
    },
    {
        "order_id": 1008,
        "status": "paid",
        "tags": "promo, templates",
        "customer": {"customer_id": "6", "name": " Marta Klein ", "country": " DE "},
        "items": [
            {"sku": " template ", "quantity": "3", "unit_price": "12,50"},
        ],
    },
    {
        "order_id": "1009",
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 1, "name": "Anna Kowalska", "country": "PL", "email": "anna@example.com"},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "50"},
        ],
    },
    {
        "order_id": 1010,
        "status": "paid",
        "tags": " free, FREE ",
        "customer": {"customer_id": 7, "name": "Jacek Nowak", "country": "   ", "email": None},
        "items": [
            {"sku": "TEMPLATE", "quantity": 1, "unit_price": "0.00"},
        ],
    },
    {
        "order_id": 1011,
        "status": "refunded",
        "tags": "books",
        "customer": {"customer_id": 8, "name": "Ewa Mazur", "country": "PL", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1012,
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 0, "name": "Jan Nowak", "country": "PL", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1013,
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 9, "name": "Adam Lis", "country": "DE", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 0, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1014,
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 10, "name": "Iga Maj", "country": "PL", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": None},
        ],
    },
    {
        "order_id": 1015,
        "status": "paid",
        "tags": "promo",
        "customer": {"customer_id": 11, "name": "Piotr Kot", "country": "PL", "email": None},
        "items": [
            {"sku": "GHOST", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1016,
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 12, "name": "Ala Nowak", "country": "FR", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "1.001"},
        ],
    },
    {
        "order_id": "001001",
        "status": "paid",
        "tags": "duplicate",
        "customer": {"customer_id": 1, "name": "Anna Kowalska", "country": "PL", "email": "anna@example.com"},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": "1002",
        "status": "   ",
        "tags": "promo",
        "customer": {"customer_id": 2, "name": "Ben Schmidt", "country": "DE", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "bad"},
        ],
    },
    {
        "order_id": 1019,
        "status": "paid",
        "tags": ["promo"],
        "customer": {"customer_id": 13, "name": "Ula Maj", "country": "PL", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 14, "name": "Olek Lis", "country": "PL", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1021,
        "status": "paid",
        "tags": "promo",
        "customer": {"customer_id": 15, "name": "Kasia Nowak", "country": "DE", "email": None},
        "items": [
            {"sku": "TEMPLATE", "quantity": 1, "unit_price": "10"},
            {"sku": "BOOK", "quantity": True, "unit_price": "20"},
        ],
    },
    {
        "order_id": 1022,
        "status": "paid",
        "tags": "books",
        "customer": {"customer_id": 16, "name": "Marek Maj", "country": "PL", "email": None},
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "NaN"},
        ],
    },
]


class Order:
    def __init__(self, order_id, status, tags, customer, items):
        if type(order_id) != int:
            raise ValueError("order_id must be int", order_id)
        if not isinstance(status, str):
            raise ValueError("status must be text: %s", status)
        if status not in {"paid", "pending", "cancelled"}:
            raise ValueError("wrong status: %s", status)
        if not isinstance(customer, dict) or len(customer) == 0:
            raise TypeError("customer must be dict and cannot be empty: %s", customer)
        if not isinstance(items, list) or items == []:
            raise TypeError("items must be list and cannot be empty: %s", items)

        self.order_id = order_id
        self.status = status
        self.tags = tags
        self.customer = customer
        self.items = items


def normalize_order(raw_order: dict) -> Order:
    raw_order_id  = raw_order.get("order_id")
    if type(raw_order_id) == int:
        order_id = raw_order_id
    elif isinstance(raw_order_id, str):
        raw_order_id = raw_order_id.strip()
        if raw_order_id.isascii() and raw_order_id.isdigit():
            order_id = int(raw_order_id)
        else:
            raise ValueError("wrong text type: %s", raw_order_id)
    else:
        raise ValueError("order_id needs to be int or ascii digit text: %s", raw_order_id)

    status = raw_order.get("status")
    if not isinstance(status, str) or not status.strip():
        raise ValueError(f"status must be str and cannot be empty: {status!r}")
    clean_status = status.strip().lower()

    customer = raw_order["customer"]
    if not isinstance(customer, dict) or len(customer) == 0:
        raise ValueError("customer needs to be dict and cannot be empty: %s", customer)

    customer_id = customer.get("customer_id")
    if type(customer_id) == int:
        customer_id = customer_id
    elif isinstance(customer_id, str):
        customer_id = customer_id.strip()
        if customer_id.isascii() and customer_id.isdigit():
            customer_id = customer_id
    else:
        raise TypeError("customer_id needs to be int or ascii digit: %s", customer["customer_id"])

    name = customer.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name needs to be str and cannot be empty: %s", name)
    clean_name = name.strip()

    country = customer.get("country")
    if not isinstance(country, str) and country is not None:
        raise TypeError("country needs to be str or None: %s", country)
    if country is None or not country.strip():
        country = "UNKNOWN"
    else:
        country = country.strip().upper()
    if country not in {"PL", "DE", "FR", "ES", "UNKNOWN"}:
        raise ValueError("wrong country: %s", country)

    email = customer.get("email")
    if email is None or not email.strip():
        email = None
    else:
        email = email.strip().lower()

    items = raw_order.get("items", [])
    if not isinstance(items, list) or items == []:
        raise TypeError("items needs to be list[dict] and cannot be empty: %s", items)

    clean_items = []
    for item in items:
        if not isinstance(item, dict):
            raise TypeError("item needs to be dict")

        sku = item.get("sku")
        if not isinstance(sku, str):
            raise ValueError("sku needs to be str")
        clean_sku = sku.strip().upper()
        if clean_sku in PRODUCT_CATALOG:
            clean_sku = PRODUCT_CATALOG[clean_sku]
        else:
            raise ValueError("wrong sku")

        quantity = item.get("quantity")
        if type(quantity) == int:
            clean_quantity = quantity
        elif isinstance(quantity, str):
            quantity = quantity.strip()
            if quantity.isascii() and quantity.isdigit():
                clean_quantity = int(quantity)
                if not clean_quantity > 0 and clean_quantity <= 1000:
                    raise ValueError("quantity must be positive and cannot be above 1000: %s", quantity)
            else:
                raise ValueError("wrong text type")
        else:
            raise TypeError("quantity needs to be int or ascii digit text: %s", quantity)
        unit_price = item.get("unit_price")

        clean_item = {
            "sku": clean_sku,
            "quantity": quantity,
            "unit_price": unit_price,
        }
        clean_items.append(clean_item)

    tags = raw_order.get("tags")

    clean_customer = {
        "customer_id": customer_id,
        "name": clean_name,
        "country": country,
        "email": email,
    }

    return Order(order_id, clean_status, tags, clean_customer, clean_items)


def transform_orders(raw_orders: list[dict]) -> tuple[list[Order], list[dict]]:
    clean = []
    rejected = []
    seen_ids = set()

    for position, raw_order in enumerate(raw_orders, start=1):
        try:
            clean_order = normalize_order(raw_order)
            if clean_order.order_id in seen_ids:
                raise ValueError(f"Duplicated id: {clean_order.order_id}")
            clean.append(clean_order)
        except (ValueError, TypeError) as exc_info:
            rejected.append({
                "position": position,
                "raw_order_id":raw_order.get("order_id"),
                "reason": str(exc_info),
            })

        seen_ids.add(clean_order.order_id)

    return clean, rejected

clean, rejected = transform_orders(RAW_ORDERS)