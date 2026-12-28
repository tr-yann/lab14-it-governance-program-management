import pytest

from lab14.valuation import DCFInputs, calculate_dcf, dcf_sensitivity


def test_dcf_calculates_enterprise_and_equity_value():
    result = calculate_dcf(
        DCFInputs(
            free_cash_flows=(100.0, 110.0, 120.0),
            discount_rate=0.10,
            terminal_growth_rate=0.02,
            net_debt=150.0,
        )
    )
    assert result.present_value_forecast == pytest.approx(271.98, abs=0.02)
    assert result.present_value_terminal > 0
    assert result.enterprise_value == pytest.approx(
        result.present_value_forecast + result.present_value_terminal
    )
    assert result.equity_value == pytest.approx(result.enterprise_value - 150.0)
    assert 0 < result.terminal_value_share < 1


def test_negative_net_debt_increases_equity_value_relative_to_enterprise_value():
    result = calculate_dcf(
        DCFInputs(
            free_cash_flows=(50.0, 60.0),
            discount_rate=0.12,
            terminal_growth_rate=0.02,
            net_debt=-25.0,
        )
    )
    assert result.equity_value == pytest.approx(result.enterprise_value + 25.0)


def test_sensitivity_returns_all_rate_growth_pairs():
    result = dcf_sensitivity(
        (100.0, 110.0),
        50.0,
        discount_rates=(0.09, 0.10),
        terminal_growth_rates=(0.01, 0.02),
    )
    assert len(result) == 4
    assert result[(0.09, 0.01)] > result[(0.10, 0.01)]
    assert result[(0.10, 0.02)] > result[(0.10, 0.01)]


def test_terminal_growth_must_remain_below_discount_rate():
    with pytest.raises(ValueError, match="below the discount rate"):
        DCFInputs((100.0,), 0.08, 0.08, 0.0)


def test_non_finite_inputs_are_rejected():
    with pytest.raises(ValueError, match="must be finite"):
        DCFInputs((float("inf"),), 0.10, 0.02, 0.0)
    with pytest.raises(ValueError, match="net debt must be finite"):
        DCFInputs((100.0,), 0.10, 0.02, float("nan"))


def test_empty_sensitivity_grid_is_rejected():
    with pytest.raises(ValueError, match="at least one discount rate"):
        dcf_sensitivity((100.0,), 0.0, (), (0.02,))


def test_terminal_value_share_is_reconciled_to_enterprise_value():
    result = calculate_dcf(
        DCFInputs(
            free_cash_flows=(80.0, 90.0, 100.0),
            discount_rate=0.11,
            terminal_growth_rate=0.025,
            net_debt=40.0,
        )
    )
    assert result.terminal_value_share == pytest.approx(
        result.present_value_terminal / result.enterprise_value
    )


def test_equity_value_can_be_negative_when_net_debt_exceeds_enterprise_value():
    result = calculate_dcf(
        DCFInputs(
            free_cash_flows=(10.0,),
            discount_rate=0.20,
            terminal_growth_rate=0.01,
            net_debt=1_000.0,
        )
    )
    assert result.equity_value < 0
