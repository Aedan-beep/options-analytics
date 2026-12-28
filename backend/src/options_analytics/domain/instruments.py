from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class OptionsContract:
    root: str
    strike: Decimal
    exp_date: date
    option_type: str


def parse_occ_symbol(symbol: str) -> OptionsContract:
    root = symbol[:-15].strip()
    if root == "":
        raise ValueError(f"Root/Ticker must not be empty: {symbol!r}")

    whole_date = symbol[-15:-9]
    if not whole_date.isdigit():
        raise ValueError(f"Date must be only digits: {whole_date!r}")
    year = int(whole_date[0:2]) + 2000
    month = int(whole_date[2:4])
    day = int(whole_date[4:6])
    exp_date = date(year, month, day)

    option_type = symbol[-9]
    if option_type not in ("C", "P"):
        raise ValueError(f"Option Type must be 'C' (Call) or 'P' (Put): {option_type}")

    strike_text = symbol[-8:]
    if not strike_text.isdigit():
        raise ValueError(f"Strike must be only digits: {strike_test!r}")
    strike = Decimal(strike_text) / 1000

    return OptionsContract(
        root=root, exp_date=exp_date, option_type=option_type, strike=strike
    )
