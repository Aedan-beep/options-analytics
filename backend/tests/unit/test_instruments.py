from datetime import date

import pytest

from options_analytics.domain.instruments import parse_occ_symbol


def test_parses_padded_call():
    result = parse_occ_symbol("AAPL  270115C00250000")

    assert result.root == "AAPL"
    assert result.strike == 250
    assert result.exp_date == date(2027, 1, 15)
    assert result.option_type == "C"


def test_parses_unpadded_call():
    result = parse_occ_symbol("AAPL270115C00250000")

    assert result.root == "AAPL"
    assert result.strike == 250
    assert result.exp_date == date(2027, 1, 15)
    assert result.option_type == "C"


def test_parses_five_digit_strike():
    result = parse_occ_symbol("NDX   270115C25000000")

    assert result.strike == 25000


def test_parses_put_with_decimal_strike():
    result = parse_occ_symbol("F     270115P00012500")

    assert result.root == "F"
    assert result.strike == 12.5
    assert result.exp_date == date(2027, 1, 15)
    assert result.option_type == "P"


def test_rejects_invalid_month():
    with pytest.raises(ValueError):
        parse_occ_symbol("AAPL  271315C00250000")


def test_rejects_invalid_option_type():
    with pytest.raises(ValueError):
        parse_occ_symbol("AAPL  270115X00250000")


def test_rejects_empty_string():
    with pytest.raises(ValueError):
        parse_occ_symbol("")


def test_rejects_no_root():
    with pytest.raises(ValueError):
        parse_occ_symbol("270115C00250000")


def test_rejects_negative_strike():
    with pytest.raises(ValueError):
        parse_occ_symbol("AAPL  270115C-0250000")


def test_rejects_space_in_date():
    with pytest.raises(ValueError):
        parse_occ_symbol("AAPL  2701 5C00250000")
