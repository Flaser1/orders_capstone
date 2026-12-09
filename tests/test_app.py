from copy import deepcopy
from pathlib import Path
import pytest
import json
import subprocess
import sys
import logging
from app import (
    parse_int,
    parse_text,
    parse_text_or_none,
    parse_money_grosze,
    normalize_quantity,
    normalize_status,
    normalize_country,
    normalize_email,
    normalize_tags,
    OrderValidationError,
    normalize_order,
    PRODUCT_CATALOG,
    transform_orders,
    build_summary,
    build_orders_obj,
    load_config,
    get_values,
    ingest,
    RAW_ORDERS,
    main,
    run_pipeline,
    get_countries,
    summarize_by_country,
    selected_paid_orders,
    summary_to_json,
    summarize_by_tag,
    summarize_by_product,
    configure_logging,
    get_allowed_countries,
)


@pytest.mark.parametrize(
    "value",
    [None, True, 3.72, "٥", 0],
    ids=["missing", "bool", "float", "not_ascii", "zero"],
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
    "amount",
    [
        None,
        "",
        "bad",
        "NaN",
        "infinity",
        "-100",
        "1.001",
        "10000000",
        "1000000.50",
        "1.23.0",
        ".5",
        "5.",
        "٥.60",
        "5.٥",
    ],
    ids=[
        "missing",
        "empty",
        "not_ascii",
        "NaN",
        "infinite",
        "negative",
        "wrong",
        "over",
        "over_with_sep",
        "two_separators",
        "empty_left_side",
        "empty_right_side",
        "not_ascii_left_side",
        "not_ascii_right_side",
    ],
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
    "quantity",
    [0, True, 1001, "10000", 10.50],
    ids=["under", "bool", "over", "over_str", "wrong_type"],
)
def test_invalid_normalize_quantity(quantity):
    with pytest.raises(ValueError, match="quantity"):
        normalize_quantity(quantity)


def test_valid_normalize_quantity():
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
    "status", ["new", "", None], ids=["wrong status", "empty", "missing"]
)
def test_invalid_normalize_status(status):
    with pytest.raises(ValueError, match="status"):
        normalize_status(status)


def test_valid_normalize_status():
    paid = "Paid"
    cancelled = "CANCELLED"
    spaces_pending = "   pendIng    "

    paid = normalize_status(paid)
    cancelled = normalize_status(cancelled)
    pending = normalize_status(spaces_pending)

    assert paid == "paid"
    assert cancelled == "cancelled"
    assert pending == "pending"


@pytest.mark.parametrize("country", [1, "BG"], ids=["wrong type", "wrong country"])
def test_invalid_normalize_country(country, allowed_countries):
    with pytest.raises(ValueError, match="country"):
        normalize_country(country, allowed_countries)


def test_valid_normalize_country(allowed_countries):
    empty_text = ""
    missing = None
    lower = "pl"
    spaces = "  De   "

    text = normalize_country(empty_text, allowed_countries)
    missing = normalize_country(missing, allowed_countries)
    lower = normalize_country(lower, allowed_countries)
    spaces = normalize_country(spaces, allowed_countries)

    assert text == "UNKNOWN"
    assert missing == "UNKNOWN"
    assert lower == "PL"
    assert spaces == "DE"


@pytest.mark.parametrize("email", [21], ids=["wrong type"])
def test_invalid_normalize_email(email):
    with pytest.raises(ValueError, match="email"):
        normalize_email(email)


def test_valid_normalize_email():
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


def test_normalize_order_invalid_customer_type(allowed_countries, raw_order):
    invalid_order = {**raw_order, "customer": "abc"}
    with pytest.raises(OrderValidationError, match="invalid_customer"):
        normalize_order(invalid_order, PRODUCT_CATALOG, allowed_countries)


def test_normalize_order_invalid_customer_name_type(raw_order, allowed_countries):
    invalid_order = {**raw_order, "customer": {**raw_order["customer"], "name": 123}}
    with pytest.raises(OrderValidationError, match="name"):
        normalize_order(invalid_order, PRODUCT_CATALOG, allowed_countries)


def test_normalize_order_invalid_customer_items_type(raw_order, allowed_countries):
    invalid_order = {**raw_order, "items": {}}
    with pytest.raises(OrderValidationError, match="invalid_items"):
        normalize_order(invalid_order, PRODUCT_CATALOG, allowed_countries)


def test_normalize_order_invalid_customer_item_type(raw_order, allowed_countries):
    invalid_order = {**raw_order, "items": [[]]}
    with pytest.raises(OrderValidationError, match="invalid_items"):
        normalize_order(invalid_order, PRODUCT_CATALOG, allowed_countries)


def test_normalize_order_invalid_customer_item_sku_type(raw_order, allowed_countries):
    invalid_order = {
        **raw_order,
        "items": [{"sku": 123, "quantity": 2, "unit_price": "47"}],
    }
    with pytest.raises(OrderValidationError, match="invalid_items"):
        normalize_order(invalid_order, PRODUCT_CATALOG, allowed_countries)


def test_wrong_second_position_transform_orders(raw_order, allowed_countries):
    raw_order["items"][1] = {"sku": "book", "quantity": 1000, "unit_price": 10.55}
    countries = {"PL", "DE", "UNKNOWN"}

    clean, rejected = transform_orders([raw_order], PRODUCT_CATALOG, allowed_countries)
    clean = build_orders_obj(clean)
    summary = build_summary(clean, rejected, 10000, countries)

    assert len(rejected) == 1
    assert clean == []
    assert summary["rejected_count"] == 1
    assert summary["selected_paid_revenue_grosze"] == 0
    assert "unit_price" in summary["rejected"][0]["detail"]


def test_same_sku_different_unit_price_transform_orders(raw_order, allowed_countries):
    countries = {"PL", "DE", "UNKNOWN"}
    raw_order["items"][1]["sku"] = "book"
    raw_order["items"][2]["sku"] = "book"
    raw_order["items"][1]["unit_price"] = "55"
    raw_order["items"][2]["unit_price"] = "67.99"

    clean, rejected = transform_orders([raw_order], PRODUCT_CATALOG, allowed_countries)
    clean_order = build_orders_obj(clean)
    summary = build_summary(clean_order, rejected, 10000, countries)

    assert rejected == []
    assert len(clean) == 1
    assert len(raw_order["items"]) == 3
    assert summary["selected_paid_units"] == 8
    assert summary["selected_paid_revenue_grosze"] == 48_895
    assert summary["paid_by_product"]["BOOK"]["orders_count"] == 1
    assert summary["paid_by_product"]["BOOK"]["revenue_grosze"] == 48_895
    assert summary["paid_by_product"]["BOOK"]["units_sold"] == 8


def test_duplicate_ids_transform_orders(raw_order, allowed_countries):
    raw_order2 = deepcopy(raw_order)
    raw_order2["status"] = "pending"
    raw_orders = [raw_order, raw_order2]

    clean, rejected = transform_orders(raw_orders, PRODUCT_CATALOG, allowed_countries)

    assert clean == []
    assert len(rejected) == 2
    assert rejected[0]["reason"] == "duplicate_id"
    assert rejected[1]["reason"] == "duplicate_id"


def test_valid_and_invalid_records_with_same_ids_transform_orders(
    raw_order, allowed_countries
):
    valid = raw_order
    invalid = deepcopy(raw_order)
    invalid["status"] = "new"
    records = [invalid, valid]

    clean, rejected = transform_orders(records, PRODUCT_CATALOG, allowed_countries)

    assert len(clean) == 1
    assert len(rejected) == 1
    assert clean[0]["status"] == "paid"
    assert rejected[0]["reason"] == "invalid_status"


def test_valid_statuses_with_countries_different_than_report_countries_transform_orders(
    raw_order, allowed_countries
):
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

    clean, rejected = transform_orders(raw_orders, PRODUCT_CATALOG, allowed_countries)

    assert len(clean) == 3
    assert rejected == []
    assert raw_order3["customer"]["country"] == "ES"


def test_paid_unit_price_zero_increases_counter_and_creates_group_build_summary(
    raw_order, allowed_countries
):
    valid = deepcopy(raw_order)
    del valid["items"][2]
    del valid["items"][1]
    valid["items"][0]["unit_price"] = "0"

    clean, rejected = transform_orders([valid], PRODUCT_CATALOG, allowed_countries)
    clean = build_orders_obj(clean)
    summary = build_summary(clean, rejected, 10000, {"PL", "DE", "UNKNOWN"})

    assert summary["selected_paid_count"] == 1
    assert summary["selected_paid_revenue_grosze"] == 0
    assert summary["paid_by_country"]["PL"]["orders_count"] == 1


def test_build_orders_obj_high_value(raw_order, allowed_countries):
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

    clean, rejected = transform_orders(orders, PRODUCT_CATALOG, allowed_countries)
    clean = build_orders_obj(clean)

    assert not clean[0].is_high_value()
    assert clean[1].is_high_value()
    assert clean[2].is_high_value()
    assert not clean[3].is_high_value()


def test_invalid_orders_transform_orders(invalid_orders, allowed_countries):
    clean, rejected = transform_orders(
        invalid_orders, PRODUCT_CATALOG, allowed_countries
    )

    assert clean == []
    assert len(rejected) == 2
    assert rejected[0]["reason"] == "invalid_id"
    assert rejected[1]["reason"] == "invalid_status"


def test_orders_without_paid_summary(raw_order, allowed_countries):
    raw_order1 = deepcopy(raw_order)
    raw_order1["status"] = "cancelled"
    raw_order2 = deepcopy(raw_order)
    raw_order2["status"] = "cancelled"
    raw_order2["order_id"] = 1001
    raw_order3 = deepcopy(raw_order)
    raw_order3["status"] = "pending"
    raw_order3["order_id"] = 1002
    raw_orders = [raw_order1, raw_order2, raw_order3]

    clean, rejected = transform_orders(raw_orders, PRODUCT_CATALOG, allowed_countries)
    clean = build_orders_obj(clean)
    summary = build_summary(clean, rejected, 10000, {"PL", "DE", "UNKNOWN"})

    assert summary["selected_paid_count"] == 0
    assert summary["valid_count"] == 3


def test_blank_orders(allowed_countries):
    orders = []

    clean, rejected = transform_orders(orders, PRODUCT_CATALOG, allowed_countries)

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


def test_unknown_report_country(raw_order, allowed_countries):
    unknown_report_country = deepcopy(raw_order)
    unknown_report_country["customer"]["country"] = "ES"

    clean = normalize_order(unknown_report_country, PRODUCT_CATALOG, allowed_countries)
    clean = build_orders_obj([clean])
    summary = build_summary(clean, [], 10000, {"PL"})

    assert len(summary["paid_by_country"]) == 0


def test_empty_country_in_report_countries(valid_env):
    env_file = valid_env(REPORT_COUNTRIES="PL,DE,")

    with pytest.raises(ValueError, match="invalid_countries"):
        load_config(env_file)


def test_unknown_log_level(valid_env):
    env_file = valid_env(LOG_LEVEL="")

    with pytest.raises(ValueError, match="value"):
        load_config(env_file)


def test_objects_and_to_dict_dont_share_mutable_fields(allowed_countries, raw_order):
    clean, rejected = transform_orders([raw_order], PRODUCT_CATALOG, allowed_countries)
    clean = build_orders_obj(clean)

    order1 = clean[0].to_dict()
    order1["items"].append({"sku": "book", "quantity": 10, "unit_price": "39.99"})
    order2 = clean[0].to_dict()

    assert len(order1["items"]) != len(order2["items"])


def test_ingest_return_a_copy(raw_orders):
    copied = ingest(raw_orders)

    assert copied is not raw_orders
    assert copied[0] is not raw_orders[0]


def test_ingest_does_not_mutate_input(raw_orders):
    original = deepcopy(raw_orders)
    ingest(raw_orders)

    assert raw_orders == original


def test_app(allowed_countries):
    raw_orders = ingest(RAW_ORDERS)

    clean, rejected = transform_orders(raw_orders, PRODUCT_CATALOG, allowed_countries)

    assert len(clean) + len(rejected) == 22
    assert raw_orders is not RAW_ORDERS
    assert len(clean) == 9
    assert len(rejected) == 13
    assert [(record["record_number"], record["reason"]) for record in rejected] == [
        (11, "invalid_status"),
        (12, "invalid_customer"),
        (13, "invalid_items"),
        (14, "invalid_items"),
        (15, "invalid_items"),
        (16, "invalid_items"),
        (18, "invalid_status"),
        (19, "invalid_tags"),
        (20, "invalid_id"),
        (21, "invalid_items"),
        (22, "invalid_items"),
        (1, "duplicate_id"),
        (17, "duplicate_id"),
    ]


def test_import_app_has_no_side_effects():
    result = subprocess.run(
        [sys.executable, "-c", "import app"],
        capture_output=True,
        text=True,
        cwd=Path(__file__).resolve().parent.parent,
    )

    assert result.returncode == 0
    assert result.stdout == ""
    assert result.stderr == ""


def test_main_success(main_env, capsys):
    main()
    out = capsys.readouterr().out
    summary = json.loads(out)

    assert summary["valid_count"] == 9
    assert summary["rejected_count"] == 13


def test_main_config_error(monkeypatch, capsys):
    monkeypatch.setenv("ALLOWED_COUNTRIES", "")

    with pytest.raises(SystemExit) as exc:
        main()

    assert exc.value.code == 2
    assert capsys.readouterr().out == ""


def test_main_processing_error(capsys, monkeypatch, main_env):
    def raise_error(*args, **kwargs):
        raise KeyError("missing field")

    monkeypatch.setattr("app.build_summary", raise_error)

    with pytest.raises(SystemExit) as exc:
        main()

    assert exc.value.code == 3
    assert capsys.readouterr().out == ""


def test_run_pipeline_is_idempotent(valid_env):
    env_file = valid_env()
    config = load_config(env_file)
    raw_orders = ingest(RAW_ORDERS)

    summary = run_pipeline(raw_orders, PRODUCT_CATALOG, config)
    summary2 = run_pipeline(raw_orders, PRODUCT_CATALOG, config)

    assert summary is not summary2
    assert summary["valid_count"] == 9
    assert summary2["valid_count"] == 9
    assert summary == summary2


def test_get_countries_unknown_country():
    with pytest.raises(OrderValidationError, match="invalid_countries"):
        get_countries("PL,GB", {"PL", "DE"})


def test_summarize_by_country_same_customer_id_and_country_counts_as_1_customer(
    raw_order, allowed_countries
):
    order1 = raw_order
    order2 = {**raw_order, "order_id": 1001}
    orders = [order1, order2]

    clean, rejected = transform_orders(orders, PRODUCT_CATALOG, allowed_countries)
    clean = build_orders_obj(clean)
    paid_orders = selected_paid_orders(clean, {"PL", "DE"})
    summarized = summarize_by_country(paid_orders)

    assert summarized["PL"]["customers_count"] == 1
    assert summarized["PL"]["orders_count"] == 2


def test_summary_to_json_nan(raw_order, allowed_countries):
    clean, rejected = transform_orders([raw_order], PRODUCT_CATALOG, allowed_countries)
    clean = build_orders_obj(clean)
    summary = build_summary(clean, rejected, 10000, {"PL", "DE", "UNKNOWN"})
    summary["selected_paid_revenue_grosze"] = float("nan")

    with pytest.raises(ValueError):
        summary_to_json(summary)


@pytest.mark.parametrize(
    "text",
    [None, 123, "", "  "],
    ids=["missing", "wrong type", "empty", "empty spaces"],
)
def test_invalid_parse_text(text):
    with pytest.raises(OrderValidationError, match="text"):
        parse_text(text)


def test_valid_parse_text():
    text1 = parse_text("abc")
    text2 = parse_text(" abc ")

    assert text1 == "abc"
    assert text2 == "abc"


def test_valid_parse_text_or_none():
    none = parse_text_or_none(None)
    text1 = parse_text_or_none("abc")
    text2 = parse_text_or_none(" abc ")

    assert none is None
    assert text1 == "abc"
    assert text2 == " abc "


@pytest.mark.parametrize("text", [123, True, []], ids=["int", "bool", "list"])
def test_invalid_types_parse_text_or_none(text):
    with pytest.raises(OrderValidationError, match="invalid_value"):
        parse_text_or_none(text)


def test_selected_paid_orders(make_order):
    paid_pl = make_order(order_id=1, status="paid", country="PL")
    paid_fr = make_order(order_id=2, status="paid", country="FR")
    pending_pl = make_order(order_id=3, status="pending", country="PL")

    result = selected_paid_orders([paid_pl, paid_fr, pending_pl], {"PL", "DE"})

    assert [order.order_id for order in result] == [1]


def test_summarize_by_product_same_sku_twice_in_one_order(make_order):
    order = make_order(
        order_id=1,
        items=[
            {
                "sku": "BOOK",
                "quantity": 2,
                "unit_price_grosze": 1000,
                "product_name": "Python Handbook",
                "category": "book",
                "line_total_grosze": 2000,
            },
            {
                "sku": "BOOK",
                "quantity": 1,
                "unit_price_grosze": 1500,
                "product_name": "Python Handbook",
                "category": "book",
                "line_total_grosze": 1500,
            },
        ],
    )

    result = summarize_by_product([order])

    assert result["BOOK"] == {
        "product_name": "Python Handbook",
        "category": "book",
        "orders_count": 1,
        "units_sold": 3,
        "revenue_grosze": 3500,
    }


def test_summarize_by_tag_counts_orders_per_tag(make_order):
    orders = [
        make_order(order_id=1, tags=("sql",)),
        make_order(order_id=2, tags=("promo", "sql")),
        make_order(order_id=3, tags=()),
    ]

    result = summarize_by_tag(orders)

    assert result == {"promo": {"orders_count": 1}, "sql": {"orders_count": 2}}
    assert list(result) == ["promo", "sql"]


def test_configure_logging_sets_level(restore_root_logger):
    configure_logging("DEBUG")

    assert logging.getLogger().level == logging.DEBUG


def test_configure_logging_unknown_level(restore_root_logger):
    with pytest.raises(ValueError):
        configure_logging("LOUD")


def test_valid_get_allowed_countries():
    valid1 = get_allowed_countries("PL,DE")
    valid2 = get_allowed_countries("pl, de")
    valid3 = get_allowed_countries("PL,pl")
    valid4 = get_allowed_countries("UNKNOWN")

    assert valid1 == {"PL", "DE"}
    assert valid2 == {"PL", "DE"}
    assert valid3 == {"PL"}
    assert valid4 == {"UNKNOWN"}


@pytest.mark.parametrize(
    "countries",
    ["PL,,DE", "PL,", "PL, ,DE", ""],
    ids=["two sep", "empty right side", "empty left side", "empty"],
)
def test_invalid_get_allowed_countries(countries):
    with pytest.raises(OrderValidationError, match="invalid_countries"):
        get_allowed_countries(countries)
