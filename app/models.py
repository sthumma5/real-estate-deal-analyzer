"""
Data models for property inputs and analysis results.
Pure data — no business logic, no I/O.
"""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class PropertyInput:
    """All user-supplied inputs for a property under evaluation."""

    address: str
    property_type: str
    purchase_price: float
    down_payment_pct: float       # e.g. 0.25 = 25 %
    interest_rate: float          # e.g. 0.075 = 7.5 %
    loan_term_years: int
    monthly_rent: float
    vacancy_rate: float           # e.g. 0.05 = 5 %
    property_taxes: float         # annual $
    insurance: float              # annual $
    maintenance: float            # annual $
    property_mgmt_pct: float      # e.g. 0.08 = 8 %
    other_expenses: float         # annual $
    year_built: Optional[int]     = None
    square_footage: Optional[int] = None
    notes: Optional[str]          = None

    # ── Derived helpers ───────────────────────────────────
    @property
    def down_payment(self) -> float:
        return self.purchase_price * self.down_payment_pct

    @property
    def loan_amount(self) -> float:
        return self.purchase_price - self.down_payment


@dataclass
class AnalysisResult:
    """Complete financial analysis output for a PropertyInput."""

    # Loan
    loan_amount: float
    monthly_payment: float

    # Income
    gross_annual_rent: float
    effective_gross_income: float

    # Expenses
    total_annual_expenses: float
    noi: float

    # Returns
    cap_rate: float
    cash_on_cash_return: float
    grm: float

    # Risk
    dscr: float
    break_even_ratio: float

    # Cash flow
    annual_cash_flow: float
    monthly_cash_flow: float

    # AI
    ai_recommendation: str
    deal_score: int               # 1 – 10

    # Projections (filled by calculator)
    projected_cash_flows: list = field(default_factory=list)
