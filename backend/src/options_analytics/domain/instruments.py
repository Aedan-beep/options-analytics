from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class OptionsContract:
    root: str
    strike: float
    exp_date: date
    option_type: str

def parse_occ_symbol(symbol: str) -> OptionsContract:
    root = symbol[0:6].strip()
    year = int(symbol[6:8]) + 2000
    month = int(symbol[8:10])
    day = int(symbol[10:12])
    exp_date = date(year, month, day)
    option_type = symbol[12]
    strike = int(symbol[14:]) / 1000
    return OptionsContract(root=root, exp_date=exp_date, option_type=option_type, strike=strike)