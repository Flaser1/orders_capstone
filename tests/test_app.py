

import pytest
from app import parse_int, parse_money_grosze, normalize_quantity, normalize_status, normalize_country, normalize_email, normalize_tags, OrderValidationError


@pytest.mark.parametrize(
    "value", [None, True, 3.72, "٥"],
    ids=["missing", "bool", "float", "not_ascii"]
)
def test_wrong_parse_int(value):

    with pytest.raises(ValueError, match="value"):
        parse_int(value)


def test_valid_parse_int():
    valid_int = 10
    valid_str = "72"
    leading_zero = "007"
    zero = 0

    valid_int = parse_int(valid_int)
    valid_str = parse_int(valid_str)
    leading_zero = parse_int(leading_zero)
    zero = parse_int(zero)

    assert valid_int == 10
    assert valid_str == 72
    assert leading_zero == 7
    assert zero == 0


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


