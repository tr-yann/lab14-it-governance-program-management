"""Deterministic DCF and enterprise-to-equity bridge for illustrative M&A analysis."""

from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Iterable


@dataclass(frozen=True)
class DCFInputs:
    free_cash_flows: tuple[float, ...]
    discount_rate: float
    terminal_growth_rate: float
    net_debt: float

    def __post_init__(self) -> None:
        if not self.free_cash_flows:
            raise ValueError("at least one forecast free cash flow is required")
        if not all(isfinite(value) for value in self.free_cash_flows):
            raise ValueError("free cash flows must be finite")
        if not 0 < self.discount_rate < 1:
            raise ValueError("discount rate must be greater than 0 and below 1")
        if not -1 < self.terminal_growth_rate < self.discount_rate:
            raise ValueError("terminal growth rate must be above -1 and below the discount rate")
        if not isfinite(self.net_debt):
            raise ValueError("net debt must be finite")


@dataclass(frozen=True)
class DCFResult:
    present_value_forecast: float
    present_value_terminal: float
    enterprise_value: float
    net_debt: float
    equity_value: float
    terminal_value_share: float


def calculate_dcf(inputs: DCFInputs) -> DCFResult:
    """Calculate enterprise value using annual end-period cash flows.

    The Gordon growth terminal value is a simplifying assumption. The output is
    a model result, not a fairness opinion, transaction price or investment
    recommendation. Currency and units are inherited from the input cash flows.
    """
    rate = inputs.discount_rate
    growth = inputs.terminal_growth_rate
    present_value_forecast = sum(
        cash_flow / ((1 + rate) ** period)
        for period, cash_flow in enumerate(inputs.free_cash_flows, start=1)
    )
    final_cash_flow = inputs.free_cash_flows[-1]
    terminal_value = final_cash_flow * (1 + growth) / (rate - growth)
    present_value_terminal = terminal_value / ((1 + rate) ** len(inputs.free_cash_flows))
    enterprise_value = present_value_forecast + present_value_terminal
    equity_value = enterprise_value - inputs.net_debt
    terminal_share = (
        present_value_terminal / enterprise_value
        if enterprise_value != 0
        else 0.0
    )
    return DCFResult(
        present_value_forecast=present_value_forecast,
        present_value_terminal=present_value_terminal,
        enterprise_value=enterprise_value,
        net_debt=inputs.net_debt,
        equity_value=equity_value,
        terminal_value_share=terminal_share,
    )


def dcf_sensitivity(
    free_cash_flows: tuple[float, ...],
    net_debt: float,
    discount_rates: Iterable[float],
    terminal_growth_rates: Iterable[float],
) -> dict[tuple[float, float], float]:
    """Return equity value for each valid discount-rate/growth-rate pair."""
    rates = tuple(discount_rates)
    growth_rates = tuple(terminal_growth_rates)
    if not rates or not growth_rates:
        raise ValueError("at least one discount rate and growth rate are required")
    results: dict[tuple[float, float], float] = {}
    for rate in rates:
        for growth in growth_rates:
            inputs = DCFInputs(
                free_cash_flows=free_cash_flows,
                discount_rate=rate,
                terminal_growth_rate=growth,
                net_debt=net_debt,
            )
            results[(rate, growth)] = calculate_dcf(inputs).equity_value
    return results
