from dataclasses import dataclass
from decimal import Decimal
from collections import Counter
from dotenv import load_dotenv
from pathlib import Path
from copy import deepcopy
import json
import sys
import os
import logging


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
        "customer": {
            "customer_id": "1",
            "name": " Anna Kowalska ",
            "country": " pl ",
            "email": " ANNA@EXAMPLE.COM ",
        },
        "items": [
            {"sku": " book ", "quantity": "2", "unit_price": "19,90"},
            {"sku": "TEMPLATE", "quantity": 1, "unit_price": "10.00"},
        ],
    },
    {
        "order_id": 1002,
        "status": "paid",
        "tags": "python, promo",
        "customer": {
            "customer_id": 2,
            "name": "Ben Schmidt",
            "country": "de",
            "email": None,
        },
        "items": [
            {"sku": "COURSE", "quantity": 1, "unit_price": "120.00"},
            {"sku": "BOOK", "quantity": "1", "unit_price": "20"},
            {"sku": " book ", "quantity": 2, "unit_price": "15.00"},
        ],
    },
    {
        "order_id": "1003",
        "status": " Pending ",
        "customer": {
            "customer_id": 1,
            "name": "Anna Kowalska",
            "country": "PL",
            "email": "anna@example.com",
        },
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
        "customer": {
            "customer_id": 4,
            "name": "Camille Martin",
            "country": "FR",
            "email": "camille@example.com",
        },
        "items": [
            {"sku": "TEMPLATE", "quantity": 2, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1006,
        "status": "paid",
        "tags": "python",
        "customer": {
            "customer_id": 4,
            "name": "Camille Martin",
            "country": "fr",
            "email": "camille@example.com",
        },
        "items": [
            {"sku": "COURSE", "quantity": "2", "unit_price": "100"},
        ],
    },
    {
        "order_id": "1007",
        "status": "paid",
        "tags": "books",
        "customer": {
            "customer_id": 5,
            "name": "Carlos Ruiz",
            "country": " es ",
            "email": "",
        },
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
        "customer": {
            "customer_id": 1,
            "name": "Anna Kowalska",
            "country": "PL",
            "email": "anna@example.com",
        },
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "50"},
        ],
    },
    {
        "order_id": 1010,
        "status": "paid",
        "tags": " free, FREE ",
        "customer": {
            "customer_id": 7,
            "name": "Jacek Nowak",
            "country": "   ",
            "email": None,
        },
        "items": [
            {"sku": "TEMPLATE", "quantity": 1, "unit_price": "0.00"},
        ],
    },
    {
        "order_id": 1011,
        "status": "refunded",
        "tags": "books",
        "customer": {
            "customer_id": 8,
            "name": "Ewa Mazur",
            "country": "PL",
            "email": None,
        },
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1012,
        "status": "paid",
        "tags": "books",
        "customer": {
            "customer_id": 0,
            "name": "Jan Nowak",
            "country": "PL",
            "email": None,
        },
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1013,
        "status": "paid",
        "tags": "books",
        "customer": {
            "customer_id": 9,
            "name": "Adam Lis",
            "country": "DE",
            "email": None,
        },
        "items": [
            {"sku": "BOOK", "quantity": 0, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1014,
        "status": "paid",
        "tags": "books",
        "customer": {
            "customer_id": 10,
            "name": "Iga Maj",
            "country": "PL",
            "email": None,
        },
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": None},
        ],
    },
    {
        "order_id": 1015,
        "status": "paid",
        "tags": "promo",
        "customer": {
            "customer_id": 11,
            "name": "Piotr Kot",
            "country": "PL",
            "email": None,
        },
        "items": [
            {"sku": "GHOST", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1016,
        "status": "paid",
        "tags": "books",
        "customer": {
            "customer_id": 12,
            "name": "Ala Nowak",
            "country": "FR",
            "email": None,
        },
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "1.001"},
        ],
    },
    {
        "order_id": "001001",
        "status": "paid",
        "tags": "duplicate",
        "customer": {
            "customer_id": 1,
            "name": "Anna Kowalska",
            "country": "PL",
            "email": "anna@example.com",
        },
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": "1002",
        "status": "   ",
        "tags": "promo",
        "customer": {
            "customer_id": 2,
            "name": "Ben Schmidt",
            "country": "DE",
            "email": None,
        },
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "bad"},
        ],
    },
    {
        "order_id": 1019,
        "status": "paid",
        "tags": ["promo"],
        "customer": {
            "customer_id": 13,
            "name": "Ula Maj",
            "country": "PL",
            "email": None,
        },
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "status": "paid",
        "tags": "books",
        "customer": {
            "customer_id": 14,
            "name": "Olek Lis",
            "country": "PL",
            "email": None,
        },
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "10"},
        ],
    },
    {
        "order_id": 1021,
        "status": "paid",
        "tags": "promo",
        "customer": {
            "customer_id": 15,
            "name": "Kasia Nowak",
            "country": "DE",
            "email": None,
        },
        "items": [
            {"sku": "TEMPLATE", "quantity": 1, "unit_price": "10"},
            {"sku": "BOOK", "quantity": True, "unit_price": "20"},
        ],
    },
    {
        "order_id": 1022,
        "status": "paid",
        "tags": "books",
        "customer": {
            "customer_id": 16,
            "name": "Marek Maj",
            "country": "PL",
            "email": None,
        },
        "items": [
            {"sku": "BOOK", "quantity": 1, "unit_price": "NaN"},
        ],
    },
]


def ingest(raw_orders: list[dict]) -> list[dict]:
    orders_copy = deepcopy(raw_orders)
    return orders_copy


def configure_logging(log_level: str):
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s %(levelname)s %(name)s - %(message)s",
    )


@dataclass(frozen=True)
class PipelineConfig:
    allowed_countries: set
    countries: set
    high_value_grosze: int
    log_level: str
    output_dir: Path


def get_values(properties: dict, key: str) -> str:
    value = properties.get(key)
    if value is None or not value.strip():
        raise OrderValidationError("invalid_value", "value: cannot be None or empty")
    return value.strip()


def get_allowed_countries(raw_countries: str) -> set:
    allowed_countries = set()
    for country in raw_countries.split(","):
        if not country.strip():
            raise OrderValidationError(
                "invalid_countries", "country: cannot be an empty text"
            )
        clean_country = country.strip().upper()
        allowed_countries.add(clean_country)

    return allowed_countries


def get_countries(raw_countries: str, allowed_countries: set) -> set:
    countries = get_allowed_countries(raw_countries)
    unknown = countries - allowed_countries
    if unknown:
        raise OrderValidationError(
            "invalid_countries", f"country: wrong country: {sorted(unknown)}"
        )

    return countries


def load_config(env_path: Path | None = None) -> PipelineConfig:
    if env_path is None:
        env_path = Path(__file__).resolve().parent / ".env"
    load_dotenv(env_path)

    raw_allowed_countries = get_values(os.environ, "ALLOWED_COUNTRIES")
    allowed_countries = get_allowed_countries(raw_allowed_countries)
    raw_countries = get_values(os.environ, "REPORT_COUNTRIES")
    countries = get_countries(raw_countries, allowed_countries)
    high_value_grosze = int(get_values(os.environ, "HIGH_VALUE_THRESHOLD_GROSZE"))
    log_level = get_values(os.environ, "LOG_LEVEL").upper()
    output_dir = get_values(os.environ, "OUTPUT_DIR")

    return PipelineConfig(
        allowed_countries,
        countries,
        high_value_grosze,
        log_level,
        env_path.parent / output_dir,
    )


class Order:
    def __init__(
        self,
        order_id: int,
        customer_id: int,
        customer_name: str,
        email: str | None,
        country: str,
        status: str,
        items: list,
        tags: tuple,
    ):
        if type(order_id) is not int:
            raise OrderValidationError("invalid_order_id", "order_id: must be int")
        if type(customer_id) is not int:
            raise OrderValidationError(
                "invalid_customer_id", "customer_id: must be int"
            )
        if not isinstance(customer_name, str) or not customer_name.strip():
            raise OrderValidationError(
                "invalid_customer_name",
                "customer_name: must be str and cannot be empty",
            )
        if not isinstance(email, str) and email is not None:
            raise OrderValidationError(
                "invalid_email", "email: email must be str or None"
            )
        if not isinstance(country, str) or not country.strip():
            raise OrderValidationError(
                "invalid_country", "country: must be str and cannot be empty"
            )
        if not isinstance(status, str):
            raise OrderValidationError("invalid_status", "status: must be text")
        if status not in {"paid", "pending", "cancelled"}:
            raise OrderValidationError(
                "invalid_status", f"status: wrong status: {status}"
            )
        if not isinstance(items, list) or items == []:
            raise OrderValidationError(
                "invalid_items", "items: must be list and cannot be empty"
            )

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

    def get_total_grosze(self):
        return sum(item["line_total_grosze"] for item in self.items)

    def get_units_count(self):
        return sum(item["quantity"] for item in self.items)

    def is_high_value(self):
        if self.get_total_grosze() >= 10000:
            return True
        return False

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "status": self.status,
            "customer": deepcopy(
                [self.customer_id, self.customer_name, self.country, self.email]
            ),
            "items": deepcopy(self.items),
            "tags": deepcopy(list(self.tags)),
            "total_grosze_revenue": self.get_total_grosze(),
            "total_units_count": self.get_units_count(),
        }

    def __repr__(self):
        return f"Order(id={self.order_id}, status={self.status!r}, total_grosze_revenue={self.get_total_grosze()})"


class OrderValidationError(ValueError):
    def __init__(self, code: str, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail


def parse_int(raw_value: object) -> int:
    if type(raw_value) is int:
        value = raw_value
    elif isinstance(raw_value, str):
        raw_value = raw_value.strip()
        if raw_value.isascii() and raw_value.isdigit():
            value = int(raw_value)
        else:
            raise OrderValidationError(
                "invalid_value", "value: text must be ascii digit"
            )
    else:
        raise OrderValidationError(
            "invalid_value", "value: needs to be int or ascii digit str"
        )
    if not 0 < value <= 1_000_000_000:
        raise OrderValidationError(
            "invalid_value", "value: needs to be above 0 and under 1 000 000 000"
        )
    return value


def parse_text(raw_value: object) -> str:
    if not isinstance(raw_value, str) or not raw_value.strip():
        raise OrderValidationError(
            "invalid_text", "invalid_text: must be str and cannot be empty"
        )
    value = raw_value.strip()
    return value


def parse_money_grosze(raw_unit_price: object) -> int:
    try:
        unit_price = parse_text(raw_unit_price)
    except OrderValidationError:
        raise OrderValidationError(
            "invalid_items", "unit_price: must be str and cannot be empty"
        )
    sep = "." if "." in unit_price else ("," if "," in unit_price else None)
    if sep is None:
        if not unit_price.isascii() or not unit_price.isdigit():
            raise OrderValidationError(
                "invalid_items", "unit_price: must be ascii digit"
            )
        unit_price_pln = Decimal(unit_price)
        if not unit_price_pln.is_finite() or not (0 <= unit_price_pln <= 1_000_000):
            raise OrderValidationError(
                "invalid_items",
                "unit_price: must be finite, non-negative and under 1_000_000",
            )
        if not unit_price_pln == unit_price_pln.quantize(Decimal("0.01")):
            raise OrderValidationError(
                "invalid_items",
                "unit_price: fraction smaller than a grosz is not allowed",
            )
        unit_price_grosze = int(unit_price_pln * 100)
    else:
        parts = unit_price.split(sep)
        if len(parts) != 2:
            raise OrderValidationError(
                "invalid_items", "unit_price: only one separator allowed"
            )
        before, after = parts
        if not before or not after:
            raise OrderValidationError(
                "invalid_items", "unit_price: before and after sep cannot be empty"
            )
        elif not before.isascii() or not before.isdigit():
            raise OrderValidationError(
                "invalid_items", "unit_price: before sep must be ascii digit text"
            )
        elif not after.isascii() or not after.isdigit():
            raise OrderValidationError(
                "invalid_items", "unit_price: after sep must be ascii digit text"
            )
        unit_price_pln = Decimal(unit_price.replace(sep, "."))
        if not unit_price_pln.is_finite() or not (0 <= unit_price_pln <= 1_000_000):
            raise OrderValidationError(
                "invalid_items",
                "unit_price: must be finite, non-negative and under 1_000_000",
            )
        if not unit_price_pln == unit_price_pln.quantize(Decimal("0.01")):
            raise OrderValidationError(
                "invalid_items",
                "unit_price: fraction smaller than a grosz is not allowed",
            )
        unit_price_grosze = int(unit_price_pln * 100)
    clean_unit_price = unit_price_grosze

    return clean_unit_price


def parse_text_or_none(raw_value: object) -> str | None:
    if not isinstance(raw_value, str) and raw_value is not None:
        raise OrderValidationError("invalid_value", "value: needs to be str or None")
    return raw_value


def normalize_quantity(raw_quantity: object) -> int:
    try:
        quantity = parse_int(raw_quantity)
    except OrderValidationError:
        raise OrderValidationError(
            "invalid_items", "quantity: needs to be int or ascii digit text"
        )
    if not 0 < quantity <= 1000:
        raise OrderValidationError(
            "invalid_items", "quantity: must be positive and cannot be above 1000"
        )
    return quantity


def normalize_status(raw_status: object) -> str:
    try:
        status = parse_text(raw_status)
    except OrderValidationError:
        raise OrderValidationError(
            "invalid_status", "status: must be str and cannot be empty"
        )
    clean_status = status.lower()
    if clean_status not in {"paid", "pending", "cancelled"}:
        raise OrderValidationError(
            "invalid_status", "status: status must be paid, pending or cancelled"
        )
    return clean_status


def normalize_country(raw_country: object, allowed_countries: set) -> str:
    try:
        country = parse_text_or_none(raw_country)
    except OrderValidationError:
        raise OrderValidationError(
            "invalid_customer", "country: needs to be str or None"
        )
    if country is None or not country.strip():
        country = "UNKNOWN"
    else:
        country = country.strip().upper()
    if country not in allowed_countries:
        raise OrderValidationError("invalid_customer", "country: wrong country")
    return country


def normalize_email(raw_email: object) -> str | None:
    try:
        email = parse_text_or_none(raw_email)
    except OrderValidationError:
        raise OrderValidationError("invalid_customer", "email: must be str or None")
    if email is None or not email.strip():
        clean_email = None
    else:
        clean_email = email.strip().lower()
    return clean_email


def normalize_tags(raw_tags: object) -> tuple:
    if not isinstance(raw_tags, str) and raw_tags is not None:
        raise OrderValidationError("invalid_tags", "tags: needs to be str or None")
    if raw_tags is not None:
        tags = raw_tags.split(",")
        seen_tags = set()
        for tag in tags:
            tag = tag.strip().lower()
            if not tag:
                continue
            seen_tags.add(tag)
        clean_tags = tuple(sorted(seen_tags))
    else:
        clean_tags = tuple()
    return clean_tags


def normalize_order(raw_order: dict, catalog: dict, allowed_countries: set) -> dict:
    raw_order_id = raw_order.get("order_id")
    try:
        order_id = parse_int(raw_order_id)
    except OrderValidationError:
        raise OrderValidationError(
            "invalid_id", "order_id:  needs to be int or ascii digit str"
        )

    raw_status = raw_order.get("status")
    clean_status = normalize_status(raw_status)

    customer = raw_order["customer"]
    if not isinstance(customer, dict) or len(customer) == 0:
        raise OrderValidationError(
            "invalid_customer", "customer: needs to be dict and cannot be empty"
        )

    raw_customer_id = customer.get("customer_id")
    try:
        customer_id = parse_int(raw_customer_id)
    except OrderValidationError:
        raise OrderValidationError(
            "invalid_customer", "customer_id: needs to be int or ascii digit str"
        )

    raw_name = customer.get("name")
    try:
        name = parse_text(raw_name)
    except OrderValidationError:
        raise OrderValidationError(
            "invalid_customer", "name: needs to be str and cannot be empty"
        )
    clean_name = name.title()

    country = customer.get("country")
    clean_country = normalize_country(country, allowed_countries)

    email = customer.get("email")
    clean_email = normalize_email(email)

    items = raw_order.get("items", [])
    if not isinstance(items, list) or items == []:
        raise OrderValidationError(
            "invalid_items", "items: needs to be list and cannot be empty"
        )

    clean_items = []
    for item in items:
        if not isinstance(item, dict):
            raise OrderValidationError("invalid_items", "item: needs to be dict")

        sku = item.get("sku")
        if not isinstance(sku, str):
            raise OrderValidationError("invalid_items", "sku: needs to be str")
        clean_sku = sku.strip().upper()
        if clean_sku not in catalog:
            raise OrderValidationError("invalid_items", "sku: wrong sku")
        sku_name, sku_category = catalog[clean_sku]

        raw_quantity = item.get("quantity")
        quantity = normalize_quantity(raw_quantity)

        raw_unit_price = item.get("unit_price")
        try:
            unit_price = parse_text(raw_unit_price)
        except OrderValidationError:
            raise OrderValidationError(
                "invalid_items", "unit_price: must be str and cannot be empty"
            )
        try:
            unit_price_grosze = parse_money_grosze(unit_price)
        except OrderValidationError as exc_info:
            raise OrderValidationError(exc_info.code, exc_info.detail)

        clean_item = {
            "sku": clean_sku,
            "quantity": quantity,
            "unit_price_grosze": unit_price_grosze,
            "product_name": sku_name,
            "category": sku_category,
            "line_total_grosze": quantity * unit_price_grosze,
        }
        clean_items.append(clean_item)

    tags = raw_order.get("tags")
    clean_tags = normalize_tags(tags)

    clean_customer = {
        "customer_id": customer_id,
        "name": clean_name,
        "country": clean_country,
        "email": clean_email,
    }

    clean_order = {
        "order_id": order_id,
        "status": clean_status,
        "tags": clean_tags,
        "customer": clean_customer,
        "items": clean_items,
    }

    return clean_order


def transform_orders(
    raw_orders: list[dict], catalog: dict, allowed_countries: set
) -> tuple[list[dict], list[dict]]:
    clean = []
    rejected = []
    orders = []

    for position, raw_order in enumerate(raw_orders, start=1):
        try:
            clean_order = normalize_order(raw_order, catalog, allowed_countries)
        except OrderValidationError as exc_info:
            rejected.append(
                {
                    "record_number": position,
                    "raw_order": deepcopy(raw_order),
                    "reason": exc_info.code,
                    "detail": exc_info.detail,
                }
            )
            continue
        orders.append((position, raw_order, clean_order))

    counts = Counter(clean_order["order_id"] for _, _, clean_order in orders)

    for position, raw_order, order in orders:
        if counts[order["order_id"]] == 1:
            clean.append(order)
        else:
            rejected.append(
                {
                    "record_number": position,
                    "raw_order": deepcopy(raw_order),
                    "reason": "duplicate_id",
                    "detail": f"Duplicated_id: {order['order_id']}",
                }
            )

    return clean, rejected


def build_orders_obj(clean_orders: list[dict]) -> list[Order]:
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

        obj = Order(
            order_id, customer_id, customer_name, email, country, status, items, tags
        )
        objects.append(obj)

    return objects


def selected_paid_orders(clean_orders: list[Order], countries: set) -> list[Order]:
    paid_orders = [
        order
        for order in clean_orders
        if order.country in countries and order.is_paid()
    ]
    return paid_orders


def summarize_by_country(paid_orders: list[Order]) -> dict:
    summary_by_country = {}
    customer_ids_by_country = {}

    for order in paid_orders:
        country = order.country
        customer_id = order.customer_id
        if country not in summary_by_country:
            summary_by_country[country] = {
                "orders_count": 0,
                "customers_count": 0,
                "units_sold": 0,
                "revenue_grosze": 0,
            }
            customer_ids_by_country[country] = set()
        summary_by_country[country]["orders_count"] += 1
        if customer_id not in customer_ids_by_country[country]:
            summary_by_country[country]["customers_count"] += 1
            customer_ids_by_country[country].add(customer_id)
        summary_by_country[country]["units_sold"] += order.get_units_count()
        summary_by_country[country]["revenue_grosze"] += order.get_total_grosze()

    return dict(sorted(summary_by_country.items()))


def summarize_by_product(paid_orders: list[Order]) -> dict:
    summary_by_product = {}
    order_ids_by_product = {}

    for order in paid_orders:
        for item in order.items:
            product = item["sku"]
            name = item["product_name"]
            category = item["category"]

            if product not in summary_by_product:
                summary_by_product[product] = {
                    "product_name": name,
                    "category": category,
                    "orders_count": 0,
                    "units_sold": 0,
                    "revenue_grosze": 0,
                }
                order_ids_by_product[product] = set()

            if order.order_id not in order_ids_by_product[product]:
                summary_by_product[product]["orders_count"] += 1
                order_ids_by_product[product].add(order.order_id)

            summary_by_product[product]["units_sold"] += item["quantity"]
            summary_by_product[product]["revenue_grosze"] += item["line_total_grosze"]

    return dict(sorted(summary_by_product.items()))


def summarize_by_tag(paid_orders: list[Order]) -> dict:
    summary_by_tag = {}

    for order in paid_orders:
        tags = order.tags
        for tag in tags:
            if tag not in summary_by_tag:
                summary_by_tag[tag] = {
                    "orders_count": 0,
                }

            summary_by_tag[tag]["orders_count"] += 1

    return dict(sorted(summary_by_tag.items()))


def build_summary(
    clean_orders: list[Order],
    rejected_orders: list[dict],
    high_value_grosze: int,
    countries: set,
) -> dict:
    paid_orders = selected_paid_orders(clean_orders, countries)
    paid_orders_units = 0
    paid_revenue_grosze = 0
    valid_order_ids = [order.order_id for order in clean_orders]
    selected_order_ids = []
    high_value_order_ids = []
    paid_by_country = summarize_by_country(paid_orders)
    paid_by_product = summarize_by_product(paid_orders)
    paid_by_tag = summarize_by_tag(paid_orders)

    for order in paid_orders:
        paid_orders_units += order.get_units_count()
        paid_revenue_grosze += order.get_total_grosze()
        selected_order_ids.append(order.order_id)
        if order.get_total_grosze() >= high_value_grosze:
            high_value_order_ids.append(order.order_id)

    summary = {
        "input_count": len(clean_orders) + len(rejected_orders),
        "valid_count": len(clean_orders),
        "rejected_count": len(rejected_orders),
        "selected_paid_count": len(paid_orders),
        "excluded_valid_count": len(clean_orders) - len(paid_orders),
        "selected_paid_units": paid_orders_units,
        "selected_paid_revenue_grosze": paid_revenue_grosze,
        "valid_order_ids": sorted(valid_order_ids),
        "selected_order_ids": sorted(selected_order_ids),
        "high_value_order_ids": sorted(high_value_order_ids),
        "paid_by_country": paid_by_country,
        "paid_by_product": paid_by_product,
        "paid_orders_by_tag": paid_by_tag,
        "rejected": rejected_orders,
    }

    return summary


def save_summary(summary: dict, output_dir: Path) -> None:
    output_path = output_dir / "orders_capstone_summary.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2, ensure_ascii=False, allow_nan=False)


def run_pipeline(raw_orders: list[dict], catalog: dict, config) -> dict:
    clean, rejected = transform_orders(raw_orders, catalog, config.allowed_countries)
    clean_obj_orders = build_orders_obj(clean)
    summary = build_summary(
        clean_obj_orders, rejected, config.high_value_grosze, config.countries
    )

    return summary


def main():
    raw_orders = ingest(RAW_ORDERS)
    logger = logging.getLogger("orders_capstone")
    try:
        config = load_config()
        configure_logging(config.log_level)
    except ValueError:
        logger.error("config error")
        sys.exit(2)

    try:
        summary = run_pipeline(raw_orders, PRODUCT_CATALOG, config)
        save_summary(summary, config.output_dir)
    except (TypeError, KeyError):
        logger.exception("processing error")
        sys.exit(3)

    for key, value in summary.items():
        logger.info("%s", (key, value))


if __name__ == "__main__":
    main()