"""
Unit tests for the financial calculator module.
Run with: pytest tests/
"""

import pytest
from app.calculator import (
    monthly_mortgage_payment,
    cap_rate,
    cash_on_cash_return,
    gross_rent_multiplier,
    debt_service_coverage_ratio,
    break_even_ratio,
    project_cash_flows,
    analyze_property,
)
from app.models import PropertyInput


# ── Fixtures ──────────────────────────────────────────────

@pytest.fixture
def good_deal():
    """A solid cash-flowing rental property."""
    return PropertyInput(
        address="123 Main St, Tulsa, OK",
        property_type="Single Family",
        purchase_price=200_000,
        down_payment_pct=0.25,
        interest_rate=0.075,
        loan_term_years=30,
        monthly_rent=2_400,
        vacancy_rate=0.05,
        property_taxes=2_500,
        insurance=1_500,
        maintenance=2_000,
        property_mgmt_pct=0.08,
        other_expenses=400,
    )


@pytest.fixture
def bad_deal():
    """An overpriced property with poor cash flow."""
    return PropertyInput(
        address="456 Elm St, Tulsa, OK",
        property_type="Single Family",
        purchase_price=450_000,
        down_payment_pct=0.25,
        interest_rate=0.08,
        loan_term_years=30,
        monthly_rent=1_800,
        vacancy_rate=0.10,
        property_taxes=6_000,
        insurance=2_500,
        maintenance=4_000,
        property_mgmt_pct=0.10,
        other_expenses=1_000,
    )


# ── Mortgage tests ────────────────────────────────────────

def test_monthly_payment_positive():
    pmt = monthly_mortgage_payment(150_000, 0.075, 30)
    assert pmt > 0

def test_monthly_payment_known_value():
    """$150k at 7.5% for 30 years ≈ $1,048/mo."""
    pmt = monthly_mortgage_payment(150_000, 0.075, 30)
    assert 1_040 < pmt < 1_060

def test_monthly_payment_zero_rate():
    pmt = monthly_mortgage_payment(120_000, 0.0, 30)
    assert abs(pmt - 333.33) < 1


# ── Metric tests ──────────────────────────────────────────

def test_cap_rate_formula():
    assert abs(cap_rate(12_000, 200_000) - 6.0) < 0.01

def test_cap_rate_zero_price():
    assert cap_rate(10_000, 0) == 0.0

def test_coc_formula():
    assert abs(cash_on_cash_return(5_000, 50_000) - 10.0) < 0.01

def test_grm_formula():
    assert abs(gross_rent_multiplier(200_000, 24_000) - 8.33) < 0.1

def test_dscr_formula():
    assert abs(debt_service_coverage_ratio(15_000, 12_000) - 1.25) < 0.01

def test_break_even_ratio():
    ber = break_even_ratio(12_000, 8_000, 25_000)
    assert abs(ber - 80.0) < 0.1


# ── Integration tests ─────────────────────────────────────

def test_good_deal_positive_cash_flow(good_deal):
    result = analyze_property(good_deal)
    assert result.monthly_cash_flow > 0

def test_bad_deal_negative_cash_flow(bad_deal):
    result = analyze_property(bad_deal)
    assert result.monthly_cash_flow < 0

def test_good_deal_cap_rate_above_threshold(good_deal):
    result = analyze_property(good_deal)
    assert result.cap_rate >= 4.0

def test_projection_length(good_deal):
    result = analyze_property(good_deal)
    assert len(result.projected_cash_flows) == 10

def test_result_fields_populated(good_deal):
    result = analyze_property(good_deal)
    assert result.noi > 0
    assert result.loan_amount > 0
    assert result.grm > 0
