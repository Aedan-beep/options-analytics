from datetime import date
from decimal import Decimal

import pytest

from options_analytics.domain.instruments import OptionsContract
from options_analytics.domain.payoff import intrinsic_value, profit_at_expiration


def make_contract(option_type: str) -> OptionsContract:
    return OptionsContract(
        root="AAPL",
        strike=Decimal(100),
        exp_date=date(2027, 1, 15),
        option_type=option_type,
    )


def test_call_above_strike():
    contract = make_contract("C")

    assert intrinsic_value(contract, Decimal(120)) == Decimal(20)


def test_call_below_strike():
    contract = make_contract("C")

    assert intrinsic_value(contract, Decimal(90)) == Decimal(0)


def test_put_above_strike():
    contract = make_contract("P")

    assert intrinsic_value(contract, Decimal(110)) == Decimal(0)


def test_put_below_strike():
    contract = make_contract("P")

    assert intrinsic_value(contract, Decimal(90)) == Decimal(10)


def test_buy_call_120():
    contract = make_contract("C")

    assert profit_at_expiration(contract, Decimal(120), Decimal(5), 1) == Decimal(1500)


def test_buy_put_120():
    contract = make_contract("P")

    assert profit_at_expiration(contract, Decimal(120), Decimal(5), 1) == Decimal(-500)


def test_call_at_105():
    contract = make_contract("C")

    assert profit_at_expiration(contract, Decimal(105), Decimal(5), 1) == Decimal(0)


def test_sell_call_at_120():
    contract = make_contract("C")

    assert profit_at_expiration(contract, Decimal(120), Decimal(5), -1) == Decimal(
        -1500
    )


def test_buy_put_at_90():
    contract = make_contract("P")

    assert profit_at_expiration(contract, Decimal(90), Decimal(4), 1) == Decimal(600)


def test_sell_put_at_90():
    contract = make_contract("P")

    assert profit_at_expiration(contract, Decimal(90), Decimal(4), -1) == Decimal(-600)


def test_buy_put_at_110():
    contract = make_contract("P")

    assert profit_at_expiration(contract, Decimal(110), Decimal(4), 1) == Decimal(-400)


def test_three_contracts_buy_call_at_120():
    contract = make_contract("C")

    assert profit_at_expiration(contract, Decimal(120), Decimal(5), 3) == Decimal(4500)


def test_buy_call_at_100():
    contract = make_contract("C")

    assert profit_at_expiration(contract, Decimal(100), Decimal(5), 1) == Decimal(-500)


def test_invalid_contract_type():
    contract = make_contract("X")

    with pytest.raises(ValueError):
        intrinsic_value(contract, Decimal(120))
