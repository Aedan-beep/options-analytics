from decimal import Decimal

from options_analytics.domain.instruments import OptionsContract

SHARES_PER_CONTRACT = 100


def intrinsic_value(contract: OptionsContract, spot: Decimal) -> Decimal:
    if contract.option_type == "C":
        return max(spot - contract.strike, Decimal(0))
    if contract.option_type == "P":
        return max(contract.strike - spot, Decimal(0))
    raise ValueError(f"Unknown option type: {contract.option_type!r}")


def profit_at_expiration(
    contract: OptionsContract, spot: Decimal, premium: Decimal, quantity: int
) -> Decimal:
    value_per_share = intrinsic_value(contract, spot)
    profit_per_share = value_per_share - premium
    profit_per_contract = SHARES_PER_CONTRACT * profit_per_share
    return profit_per_contract * quantity
