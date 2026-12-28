import pytest
from datetime import date

from options_analytics.domain.instruments import parse_occ_symbol

def test_parses_padded_call():
    result = parse_occ_symbol("AAPL  270115C00250000")

    assert result.root == "AAPL"
    assert result.strike == 250
    assert result.exp_date == date(2027, 1, 15)
    assert result.option_type == "C"