

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from collections import Counter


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
    def __init__(self, order_id: int, customer_id: int, customer_name: str, email: str | None, country: str, status: str, items: list, tags: tuple):
        if type(order_id) != int:
            raise OrderValidationError("invalid_order_id","order_id: must be int")
        if type(customer_id) != int:
            raise OrderValidationError("invalid_customer_id", "customer_id: must be int")
        if not isinstance(customer_name, str) or not customer_name.strip():
            raise OrderValidationError("invalid_customer_name", "customer_name: must be str and cannot be empty")
        if not isinstance(email, str) and email is not None:
            raise OrderValidationError("invalid_email", "email: email must be str or None")
        if not isinstance(country, str) or not country.strip():
            raise OrderValidationError("invalid_country", "country: must be str and cannot be empty")
        if not isinstance(status, str):
            raise OrderValidationError("invalid_status","status: must be text")
        if status not in {"paid", "pending", "cancelled"}:
            raise OrderValidationError("invalid_status",f"status: wrong status: {status}")
        if not isinstance(items, list) or items == []:
            raise OrderValidationError("invalid_items", "items: must be list and cannot be empty")

        self.order_id = order_id
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.email = email
        self.country = country
        self.status = status
        self.tags = tags
        self.items = items


    def is_paid(self):
        if self.status == "paid":
            return True
        return False


    def get_total_grosze


class OrderValidationError(ValueError):
    def __init__(self, code: str, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail


def normalize_order(raw_order: dict) -> dict:
    raw_order_id  = raw_order.get("order_id")
    if type(raw_order_id) == int:
        order_id = raw_order_id
    elif isinstance(raw_order_id, str):
        raw_order_id = raw_order_id.strip()
        if raw_order_id.isascii() and raw_order_id.isdigit():
            order_id = int(raw_order_id)
        else:
            raise OrderValidationError("invalid_order_id", "order_id: text must be ascii digit")
    else:
        raise OrderValidationError("invalid_order_id", "order_id: needs to be int or ascii digit str")

    status = raw_order.get("status")
    if not isinstance(status, str) or not status.strip():
        raise OrderValidationError("invalid_status", "status: must be str and cannot be empty")
    clean_status = status.strip().lower()
    if clean_status not in {"paid", "pending", "cancelled"}:
        raise OrderValidationError("invalid_status", "status: status must be paid, pending or cancelled")

    customer = raw_order["customer"]
    if not isinstance(customer, dict) or len(customer) == 0:
        raise OrderValidationError("invalid_customer", "customer: needs to be dict and cannot be empty")

    customer_id = customer.get("customer_id")
    if type(customer_id) == int:
        customer_id = customer_id
    elif isinstance(customer_id, str):
        customer_id = customer_id.strip()
        if customer_id.isascii() and customer_id.isdigit():
            customer_id = int(customer_id)
        else:
            raise OrderValidationError("invalid_customer_id", "customer_id: text must be ascii digit")
    else:
        raise OrderValidationError("invalid_customer_id","customer_id: needs to be int or ascii digit")

    name = customer.get("name")
    if not isinstance(name, str) or not name.strip():
        raise OrderValidationError("invalid_name", "name: needs to be str and cannot be empty")
    clean_name = name.strip()

    country = customer.get("country")
    if not isinstance(country, str) and country is not None:
        raise OrderValidationError("country needs to be str or None: %s", country)
    if country is None or not country.strip():
        country = "UNKNOWN"
    else:
        country = country.strip().upper()
    if country not in {"PL", "DE", "FR", "ES", "UNKNOWN"}:
        raise OrderValidationError("invalid_country", "country: wrong country")

    email = customer.get("email")
    if email is None or not email.strip():
        email = None
    else:
        email = email.strip().lower()

    items = raw_order.get("items", [])
    if not isinstance(items, list) or items == []:
        raise OrderValidationError("invalid_items", "items: needs to be list and cannot be empty")

    clean_items = []
    for item in items:
        if not isinstance(item, dict):
            raise OrderValidationError("invalid_item", "item: needs to be dict")

        sku = item.get("sku")
        if not isinstance(sku, str):
            raise OrderValidationError("invalid_sku", "sku: needs to be str")
        clean_sku = sku.strip().upper()
        if clean_sku in PRODUCT_CATALOG:
            clean_sku = PRODUCT_CATALOG[clean_sku]
        else:
            raise OrderValidationError("invalid_sku", "sku: wrong sku")

        quantity = item.get("quantity")
        if type(quantity) == int:
            clean_quantity = quantity
        elif isinstance(quantity, str):
            quantity = quantity.strip()
            if quantity.isascii() and quantity.isdigit():
                clean_quantity = int(quantity)
                if not clean_quantity > 0 and clean_quantity <= 1000:
                    raise OrderValidationError("invalid_quantity", "quantity: must be positive and cannot be above 1000")
            else:
                raise OrderValidationError("invalid_quantity", "quantity: must be ascii digit text")
        else:
            raise OrderValidationError("invalid_quantity", "quantity: needs to be int or ascii digit text")

        unit_price = item.get("unit_price")
        if not isinstance(unit_price, str) or not unit_price.strip():
            raise OrderValidationError(
                "invalid_unit_price",
                "unit_price: must be str and cannot be empty"
            )
        striped_unit_price = unit_price.strip()
        sep = "." if "." in striped_unit_price else ("," if "," in striped_unit_price else None)
        if sep is None:
            if not striped_unit_price.isascii() or not striped_unit_price.isdigit():
                raise OrderValidationError("invalid_unit_price", "unit_price: must be ascii digit")
            unit_price_pln = Decimal(striped_unit_price)
            if not unit_price_pln.is_finite() or not (0 <= unit_price_pln <= 1_000_000):
                raise OrderValidationError("invalid_unit_price", "unit_price: must be finite, non-negative and under 1_000_000")
            if not unit_price_pln == unit_price_pln.quantize(Decimal("0.01")):
                raise OrderValidationError("invalid_unit_price", "unit_price: fraction smaller than a grosz is not allowed")
            unit_price_grosze = int(unit_price_pln * 100)
        else:
            parts = striped_unit_price.split(sep)
            if len(parts) != 2:
                raise OrderValidationError("invalid_unit_price", "unit_price: only one separator allowed")
            before, after = parts
            if not before or not after:
                raise OrderValidationError("invalid_unit_price", "unit_price: before and after sep cannot be empty")
            elif not before.isascii() or not before.isdigit():
                raise OrderValidationError("invalid_unit_price", "unit_price: before sep must be ascii digit text")
            elif not after.isascii() or not after.isdigit():
                raise OrderValidationError("invalid_unit_price", "unit_price: after sep must be ascii digit text")
            unit_price_pln = Decimal(striped_unit_price.replace(sep, "."))
            if not unit_price_pln.is_finite() or not (0 <= unit_price_pln <= 1_000_000):
                raise OrderValidationError("invalid_unit_price", "unit_price: must be finite, non-negative and under 1_000_000")
            if not unit_price_pln == unit_price_pln.quantize(Decimal("0.01")):
                raise OrderValidationError("invalid_unit_price", "unit_price: fraction smaller than a grosz is not allowed")
            unit_price_grosze = int(unit_price_pln * 100)
        clean_unit_price = unit_price_grosze

        clean_item = {
            "sku": clean_sku,
            "quantity": clean_quantity,
            "unit_price_grosze": clean_unit_price,
            "product_name": clean_sku[0],
            "category": clean_sku[1],
            "line_total_grosze": clean_quantity * clean_unit_price  ,
        }
        clean_items.append(clean_item)

    tags = raw_order.get("tags")
    if not isinstance(tags, str) and tags is not None:
        raise OrderValidationError("invalid_tags", "tags: needs to be str or None")
    if tags is not None:
        tags = tags.split(",")
        seen_tags = set()
        for tag in tags:
            tag = tag.strip().lower()
            if not tag:
                continue
            seen_tags.add(tag)
        clean_tags = tuple(sorted(seen_tags))
    else:
        clean_tags = tuple()



    clean_customer = {
        "customer_id": customer_id,
        "name": clean_name,
        "country": country,
        "email": email,
    }

    clean_order = {
        "order_id": order_id,
        "status": clean_status,
        "tags": clean_tags,
        "customer": clean_customer,
        "items": clean_items,
    }

    return clean_order


def transform_orders(raw_orders: list[dict]) -> tuple[list[dict], list[dict]]:
    clean = []
    rejected = []
    orders = []

    for position, raw_order in enumerate(raw_orders, start=1):
        try:
            clean_order = normalize_order(raw_order)
        except OrderValidationError as exc_info:
            rejected.append({
                "record_number": position,
                "raw_order":raw_order.copy(),
                "reason": exc_info.code,
                "detail": exc_info.detail
            })
            continue
        orders.append((position, raw_order, clean_order))

    counts = Counter(clean_order["order_id"] for _, _, clean_order in orders)

    for position, raw_order, order in orders:
        if counts[order["order_id"]] == 1:
            clean.append(order)
        else:
            rejected.append({
                "record_number": position,
                "raw_order": raw_order.copy(),
                "reason": "duplicate_id",
                "detail": f"Duplicated_id: {order["order_id"]}",
            })

    return clean, rejected

clean, rejected = transform_orders(RAW_ORDERS)


def transform_orders_to_object(clean_orders: list[dict]) -> list[Order]:
    objects = []
    for order in clean_orders:
        order_id = order["order_id"]
        customer = order["customer"]
        customer_id = customer["customer_id"]
        customer_name = customer["name"]
        email = customer["email"]
        country = customer["country"]
        status = order["status"]
        items = order["items"]
        tags = order["tags"]

        object = Order(order_id, customer_id, customer_name, email, country, status, items, tags)
        objects.append(object)

    return objects

obj_orders = transform_orders_to_object(clean)
