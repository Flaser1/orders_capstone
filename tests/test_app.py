

from copy import deepcopy
import pytest
from app import parse_int, parse_money_grosze, normalize_quantity, normalize_status, normalize_country, normalize_email, normalize_tags, OrderValidationError, normalize_order, PRODUCT_CATALOG, transform_orders, build_summary, build_orders_obj, load_config, get_values
from types import SimpleNamespace


@pytest.mark.parametrize(
    "value", [None, True, 3.72, "٥", 0],
    ids=["missing", "bool", "float", "not_ascii", "zero"]
)
def test_wrong_parse_int(value):

    with pytest.raises(ValueError, match="value"):
        parse_int(value)


def test_valid_parse_int():
    valid_int = 10
    valid_str = "72"
    leading_zero = "007"

    valid_int = parse_int(valid_int)
    valid_str = parse_int(valid_str)
    leading_zero = parse_int(leading_zero)

    assert valid_int == 10
    assert valid_str == 72
    assert leading_zero == 7


@pytest.mark.parametrize(
    "amount", [None, "", "bad", "NaN", "infinity", "-100", "1.001"],
    ids=["missing", "empty", "not_ascii", "NaN", "infinite", "negative", "wrong"]
)
def test_invalid_amount_parse_money_grosze(amount):
    with pytest.raises(ValueError, match="price"):
        parse_money_grosze(amount)


def test_valid_amount_parse_money_grosze():
    zero = "0"
    valid = "120.50"
    one = "1.000"
    leading_zero = "0.29"

    zero = parse_money_grosze(zero)
    valid = parse_money_grosze(valid)
    one = parse_money_grosze(one)
    leading_zero = parse_money_grosze(leading_zero)

    assert zero == 0
    assert valid == 12050
    assert one == 100
    assert leading_zero == 29


@pytest.mark.parametrize(
    "quantity", [0, True, 1001, "10000", 10.50],
    ids=["under", "bool", "over", "over", "wrong_type"]
)
def test_invalid_parse_quantity(quantity):
    with pytest.raises(ValueError, match="quantity"):
        normalize_quantity(quantity)


def test_valid_parse_quantity():
    valid = 1
    valid2 = 1000
    valid_str = "10"

    valid = normalize_quantity(valid)
    valid2 = normalize_quantity(valid2)
    valid_str = normalize_quantity(valid_str)

    assert valid_str == 10
    assert valid == 1
    assert valid2 == 1000


@pytest.mark.parametrize(
    "status", ["new", "", None],
    ids=["wrong status", "empty", "missing"]
)
def test_invalid_parse_status(status):
    with pytest.raises(ValueError, match="status"):
        normalize_status(status)


def test_valid_parse_status():
    paid = "Paid"
    cancelled = "CANCELLED"
    spaces_pending = "   pendIng    "

    paid = normalize_status(paid)
    cancelled = normalize_status(cancelled)
    pending = normalize_status(spaces_pending)

    assert paid == "paid"
    assert cancelled == "cancelled"
    assert pending == "pending"


@pytest.mark.parametrize(
    "country", [1, "BG"],
    ids=["wrong type", "wrong country"]
)
def test_invalid_normalize_country(country):
    with pytest.raises(ValueError, match="country"):
        normalize_country(country)


def test_valid_normalize_country():
    empty_text = ""
    missing = None
    lower = "pl"
    spaces = "  De   "

    text = normalize_country(empty_text)
    missing = normalize_country(missing)
    lower = normalize_country(lower)
    spaces = normalize_country(spaces)

    assert text == "UNKNOWN"
    assert missing == "UNKNOWN"
    assert lower == "PL"
    assert spaces == "DE"


@pytest.mark.parametrize(
    "email", [21],
    ids=["wrong type"]
)
def test_invalid_normalize_email(email):
    with pytest.raises(ValueError, match="email"):
        normalize_email(email)


def test_valid_normalize_event():
    missing = None
    empty = " "
    upper = "ANNA@GMAIL.COM"

    missing = normalize_email(missing)
    empty = normalize_email(empty)
    upper = normalize_email(upper)

    assert missing is None
    assert empty is None
    assert upper == "anna@gmail.com"


def test_valid_normalize_tags():
    duplicates = "free, free, discount"
    empty = " , "
    wrong_type = []

    duplicates = normalize_tags(duplicates)
    empty = normalize_tags(empty)
    try:
        wrong_type = normalize_tags(wrong_type)
    except OrderValidationError as exc:
        wrong_type = exc.code

    assert duplicates == ("discount", "free")
    assert empty == ()
    assert wrong_type == "invalid_tags"


def test_wrong_second_position_transform_orders(raw_order):
    raw_order["items"][1] = {"sku": "book", "quantity": 1000, "unit_price": 10.55}
    countries = {"PL", "DE", "UNKNOWN"}

    clean, rejected = transform_orders([raw_order], PRODUCT_CATALOG)
    summary = build_summary(clean, rejected, 10000, countries)

    assert len(rejected) == 1
    assert clean == []
    assert summary["rejected_count"] == 1
    assert summary["selected_paid_revenue_grosze"] == 0
    assert "unit_price" in summary["rejected"][0]["detail"]


def test_same_sku_different_unit_price_transform_orders(raw_order):
    countries = {"PL", "DE", "UNKNOWN"}
    raw_order["items"][1]["sku"] = "book"
    raw_order["items"][2]["sku"] = "book"
    raw_order["items"][1]["unit_price"] = "55"
    raw_order["items"][2]["unit_price"] = "67.99"

    clean, rejected = transform_orders([raw_order], PRODUCT_CATALOG)
    clean_order = build_orders_obj(clean)
    summary = build_summary(clean_order, rejected, 10000, countries)

    assert rejected == []
    assert len(clean) == 1
    assert len(raw_order["items"]) == 3
    assert summary["selected_paid_units"] == 8
    assert summary["selected_paid_revenue_grosze"] == 48_895
    assert summary["paid_by_product"][("Python Handbook", "book")]["orders_count"] == 1
    assert summary["paid_by_product"][("Python Handbook", "book")]["revenue_grosze"] == 48_895
    assert summary["paid_by_product"][("Python Handbook", "book")]["units_sold"] == 8


def test_duplicate_ids_transform_orders(raw_order):
    raw_order2 = deepcopy(raw_order)
    raw_order2["status"] = "pending"
    raw_orders = [raw_order, raw_order2]

    clean, rejected = transform_orders(raw_orders, PRODUCT_CATALOG)

    assert clean == []
    assert len(rejected) == 2
    assert rejected[0]["reason"] == "duplicate_id"
    assert rejected[1]["reason"] == "duplicate_id"


def test_valid_and_invalid_records_with_same_ids_transform_orders(raw_order):
    valid = raw_order
    invalid = deepcopy(raw_order)
    invalid["status"] = "new"
    records = [invalid, valid]

    clean, rejected = transform_orders(records, PRODUCT_CATALOG)

    assert len(clean) == 1
    assert len(rejected) == 1
    assert clean[0]["status"] == "paid"
    assert rejected[0]["reason"] == "invalid_status"


def test_valid_statuses_with_countries_different_than_report_countries_transform_orders(raw_order):
    raw_order1 = deepcopy(raw_order)
    raw_order1["customer"]["country"] = "ES"
    raw_order2 = deepcopy(raw_order)
    raw_order2["order_id"] = 1002
    raw_order2["status"] = "pending"
    raw_order2["customer"]["country"] = "FR"
    raw_order3 = deepcopy(raw_order)
    raw_order3["status"] = "cancelled"
    raw_order3["customer"]["country"] = "ES"
    raw_order3["order_id"] = 1003
    raw_orders = [raw_order1, raw_order2, raw_order3]

    clean, rejected = transform_orders(raw_orders, PRODUCT_CATALOG)

    assert len(clean) == 3
    assert rejected == []
    assert raw_order3["customer"]["country"] == "ES"


def test_paid_unit_price_zero_increases_counter_and_creates_group_build_summary(raw_order):
    valid = deepcopy(raw_order)
    del valid["items"][2]
    del valid["items"][1]
    valid["items"][0]["unit_price"] = "0"

    clean, rejected = transform_orders([valid], PRODUCT_CATALOG)
    clean = build_orders_obj(clean)
    summary = build_summary(clean, rejected, 10000, {"PL", "DE", "UNKNOWN"})

    assert summary["selected_paid_count"] == 1
    assert summary["selected_paid_revenue_grosze"] == 0
    assert summary["paid_by_country"]["PL"]["orders_count"] == 1


def test_high_value_summary(raw_order):
    under = deepcopy(raw_order)
    under["order_id"] = 1001
    del under["items"][1]
    del under["items"][0]
    exactly = deepcopy(raw_order)
    exactly["items"][2]["unit_price"] = "10000"
    del exactly["items"][1]
    del exactly["items"][0]
    exactly["order_id"] = 1002
    over = deepcopy(raw_order)
    over["order_id"] = 1003
    zero = deepcopy(raw_order)
    del zero["items"][2]
    del zero["items"][1]
    zero["order_id"] = 1004
    zero["items"][0]["unit_price"] = "0"
    orders = [under, exactly, over, zero]

    clean, rejected = transform_orders(orders, PRODUCT_CATALOG)
    clean = build_orders_obj(clean)

    assert clean[0].is_high_value() == False
    assert clean[1].is_high_value() == True
    assert clean[2].is_high_value() == True
    assert clean[3].is_high_value() == False


def test_invalid_orders_transform_orders(invalid_orders):
    clean, rejected = transform_orders(invalid_orders, PRODUCT_CATALOG)

    assert clean == []
    assert len(rejected) == 2
    assert rejected[0]["reason"] == "invalid_id"
    assert rejected[1]["reason"] == "invalid_status"


def test_orders_without_paid_summary(raw_order):
    raw_order1 = deepcopy(raw_order)
    raw_order1["status"] = "cancelled"
    raw_order2 = deepcopy(raw_order)
    raw_order2["status"] = "cancelled"
    raw_order2["order_id"] = 1001
    raw_order3 = deepcopy(raw_order)
    raw_order3["status"] = "pending"
    raw_order3["order_id"] = 1002
    raw_orders = [raw_order1, raw_order2, raw_order3]

    clean, rejected = transform_orders(raw_orders, PRODUCT_CATALOG)
    clean = build_orders_obj(clean)
    summary = build_summary(clean, rejected, 10000, {"PL", "DE", "UNKNOWN"})

    assert summary["selected_paid_count"] == 0
    assert summary["valid_count"] == 3


def test_blank_orders():
    orders = []

    clean, rejected = transform_orders(orders, PRODUCT_CATALOG)

    assert clean == []
    assert rejected == []


def test_env_wins_over_environ(valid_env, monkeypatch):
    env_file = valid_env(REPORT_COUNTRIES="FR,ES")
    monkeypatch.setenv("REPORT_COUNTRIES", "PL")

    config = load_config(env_file)

    assert config.countries == {"PL"}


def test_missing_and_empty_key_env():
    with pytest.raises(ValueError, match="value"):
        get_values({}, "REPORT_COUNTRIES")
    with pytest.raises(ValueError, match="value"):
        get_values({"REPORT_COUNTRIES": ""}, "REPORT_COUNTRIES")


def test_unknown_report_country(raw_order):
    unknown_report_country = deepcopy(raw_order)
    unknown_report_country["customer"]["country"] = "ES"

    clean = normalize_order(unknown_report_country, PRODUCT_CATALOG)
    clean = build_orders_obj([clean])
    summary = build_summary(clean, [], 10000, {"PL"})

    assert len(summary["paid_by_country"]) == 0






