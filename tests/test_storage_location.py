import pytest
from warehouse_analytics.errors import InvalidLocationCodeError

from warehouse_analytics.storage_location import parse_location_code


def test_parse_location_code():
    location = parse_location_code("A-03-12-2")

    assert location.aisle == "A"
    assert location.rack == "03"
    assert location.slot == "12"
    assert location.level == "2"


def test_parse_highest_location_code():
    location = parse_location_code("Z-99-99-6")

    assert location.aisle == "Z"
    assert location.rack == "99"
    assert location.slot == "99"
    assert location.level == "6"


def test_parse_lowest_location_code():
    location = parse_location_code("A-01-01-1")

    assert location.aisle == "A"
    assert location.rack == "01"
    assert location.slot == "01"
    assert location.level == "1"


def test_parse_location_code_rejects_empty_string():
    with pytest.raises(InvalidLocationCodeError):
        parse_location_code("")


@pytest.mark.parametrize(
    "code, part",
    [
        ("a-01-01-1", "aisle"),
        ("1-01-01-1", "aisle"),
        ("A-1-01-1", "rack"),
        ("A-101-01-1", "rack"),
        ("A-00-01-1", "rack"),
        ("A-01-01-0", "level"),
        ("A-01-01-7", "level"),
        (" A-01-01-1", "aisle"),
        ("A-01-01-1 ", "level"),
        ("A- 01-01-1", "rack"),
        ("A-01-00-1", "slot"),
        ("Ä-01-01-1", "aisle"),
        ("A-01-01", "location code"),
        ("A-01-01-1-1", "location code"),
        ("A-٠١-01-1", "rack"),
        ("A-01-01-²", "level"),
    ],
)
def test_parse_location_code_rejects_invalid_code(code, part):
    with pytest.raises(InvalidLocationCodeError, match=part):
        parse_location_code(code)


def test_location_converts_back_to_code():
    location = parse_location_code("A-03-12-2")

    assert location.to_code() == "A-03-12-2"
