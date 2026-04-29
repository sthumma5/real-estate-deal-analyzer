"""
Financial calculator — pure functions, no I/O, no side effects.
Fully unit-testable in isolation.
"""

from app.config import config
from app.models import PropertyInput, AnalysisResult


# ──────────────────────────────────────────────────────────
# Loan
# ──────────────────────────────────────────────────────────

def monthly_mortgage_payment(principal: float, annual_rate: float, years: int) -> float:
    """Calculate fixed-rate monthly mortgage payment."""
    if annual_rate == 0:
        return principal / (years * 12)
    r = annual_rate / 12
    n = years * 12
    return principal * (r * (1 + r) ** n) / ((1 + r) ** n - 1)


# ──────────────────────────────────────────────────────────
# Core metrics
# ──────────────────────────────────────────────────────────

def net_operating_income(egi: float, total_expenses: float) -> float:
    return egi - total_expenses


def cap_rate(noi: float, purchase_price: float) -> float:
    return (noi / purchase_price) * 100 if purchase_price else 0.0


def cash_on_cash_return(annual_cash_flow: float, down_payment: float) -> float:
    return (annual_cash_flow / down_payment) * 100 if down_payment else 0.0


def gross_rent_multiplier(purchase_price: float, gross_annual_rent: float) -> float:
    return purchase_price / gross_annual_rent if gross_annual_rent else 0.0


def debt_service_coverage_ratio(noi: float, annual_debt_service: float) -> float:
    return noi / annual_debt_service if annual_debt_service else float("inf")


def break_even_ratio(annual_debt_service: float, total_expenses: float, egi: float) -> float:
    return (annual_debt_service + total_expenses) / egi * 100 if egi else 100.0


# ──────────────────────────────────────────────────────────
# Projection
# ──────────────────────────────────────────────────────────

def project_cash_flows(
    base_rent: float,
    base_expenses: float,
    vacancy_rate: float,
    annual_debt_service: float,
    years: int = config.PROJECTION_YEARS,
) -> list:
    """Project annual cash flows with rent growth and expense inflation."""
    flows = []
    for y in range(1, years + 1):
        rent = base_rent * (1 + config.RENT_GROWTH_RATE) ** (y - 1)
        exp  = base_expenses * (1 + config.EXPENSE_GROWTH_RATE) ** (y - 1)
        egi  = rent * (1 - vacancy_rate)
        noi  = egi - exp
        flows.append(round(noi - annual_debt_service, 2))
    return flows


# ──────────────────────────────────────────────────────────
# Main entry point
# ──────────────────────────────────────────────────────────

def analyze_property(prop: PropertyInput, ai_engine=None) -> AnalysisResult:
    """
    Run a complete financial analysis on a PropertyInput.

    Args:
        prop:       Populated PropertyInput dataclass.
        ai_engine:  Optional AIEngine instance. If None, AI section is skipped.

    Returns:
        Populated AnalysisResult dataclass.
    """
    # Loan
    monthly_pmt  = monthly_mortgage_payment(prop.loan_amount, prop.interest_rate, prop.loan_term_years)
    annual_debt  = monthly_pmt * 12

    # Income
    gross_rent   = prop.monthly_rent * 12
    vacancy_loss = gross_rent * prop.vacancy_rate
    egi          = gross_rent - vacancy_loss

    # Expenses
    mgmt_cost  = egi * prop.property_mgmt_pct
    total_exp  = (
        prop.property_taxes + prop.insurance +
        prop.maintenance + mgmt_cost + prop.other_expenses
    )

    # Metrics
    noi        = net_operating_income(egi, total_exp)
    cr         = cap_rate(noi, prop.purchase_price)
    annual_cf  = noi - annual_debt
    monthly_cf = annual_cf / 12
    coc        = cash_on_cash_return(annual_cf, prop.down_payment)
    grm        = gross_rent_multiplier(prop.purchase_price, gross_rent)
    dscr       = debt_service_coverage_ratio(noi, annual_debt)
    ber        = break_even_ratio(annual_debt, total_exp, egi)
    projections = project_cash_flows(gross_rent, total_exp, prop.vacancy_rate, annual_debt)

    # AI
    if ai_engine:
        ai_rec, score = ai_engine.analyze_deal(prop, {
            "cap_rate": cr, "cash_on_cash": coc, "noi": noi,
            "monthly_cash_flow": monthly_cf, "annual_cash_flow": annual_cf,
            "dscr": dscr, "grm": grm, "break_even_ratio": ber,
        })
    else:
        ai_rec, score = "AI engine not configured.", 0

    return AnalysisResult(
        loan_amount=prop.loan_amount,
        monthly_payment=monthly_pmt,
        gross_annual_rent=gross_rent,
        effective_gross_income=egi,
        total_annual_expenses=total_exp,
        noi=noi,
        cap_rate=cr,
        cash_on_cash_return=coc,
        grm=grm,
        dscr=dscr,
        break_even_ratio=ber,
        annual_cash_flow=annual_cf,
        monthly_cash_flow=monthly_cf,
        ai_recommendation=ai_rec,
        deal_score=score,
        projected_cash_flows=projections,
    )
