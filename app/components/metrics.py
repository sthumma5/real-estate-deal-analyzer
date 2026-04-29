"""
Metrics components — KPI strip, breakdown table, benchmark table, AI panel.
"""

import pandas as pd
import streamlit as st

from app.config import config
from app.models import AnalysisResult, PropertyInput
from app.utils import benchmark_status


def render_kpi_strip(result: AnalysisResult) -> None:
    """Top-row KPI cards."""
    k1, k2, k3, k4 = st.columns(4)
    k1.metric(
        "💵 Monthly Cash Flow",
        f"${result.monthly_cash_flow:,.0f}",
        delta="Positive ✓" if result.monthly_cash_flow >= 0 else "Negative ✗",
        delta_color="normal" if result.monthly_cash_flow >= 0 else "inverse",
    )
    k2.metric("📊 Cap Rate",     f"{result.cap_rate:.2f}%",
              delta="Strong" if result.cap_rate >= config.CAP_RATE_GOOD else "Below target")
    k3.metric("💹 Cash-on-Cash", f"{result.cash_on_cash_return:.2f}%",
              delta="Strong" if result.cash_on_cash_return >= config.COC_GOOD else "Below target")
    k4.metric("🛡️ DSCR",         f"{result.dscr:.2f}",
              delta="Healthy" if result.dscr >= config.DSCR_GOOD else "Tight")


def render_breakdown_table(result: AnalysisResult, prop: PropertyInput) -> None:
    """Full income / expense / cash-flow breakdown."""
    mgmt = result.effective_gross_income * prop.property_mgmt_pct
    rows = [
        ("Purchase Price",         f"${prop.purchase_price:,.0f}"),
        ("Down Payment",           f"${prop.down_payment:,.0f}"),
        ("Loan Amount",            f"${result.loan_amount:,.0f}"),
        ("Monthly Mortgage",       f"${result.monthly_payment:,.0f}"),
        ("───────────────",        ""),
        ("Gross Annual Rent",      f"${result.gross_annual_rent:,.0f}"),
        ("Vacancy Loss",           f"-${result.gross_annual_rent * prop.vacancy_rate:,.0f}"),
        ("Effective Gross Income", f"${result.effective_gross_income:,.0f}"),
        ("───────────────",        ""),
        ("Property Taxes",         f"-${prop.property_taxes:,.0f}"),
        ("Insurance",              f"-${prop.insurance:,.0f}"),
        ("Maintenance",            f"-${prop.maintenance:,.0f}"),
        ("Prop. Management",       f"-${mgmt:,.0f}"),
        ("Other Expenses",         f"-${prop.other_expenses:,.0f}"),
        ("Total Expenses",         f"-${result.total_annual_expenses:,.0f}"),
        ("───────────────",        ""),
        ("Net Operating Income",   f"${result.noi:,.0f}"),
        ("Annual Debt Service",    f"-${result.monthly_payment * 12:,.0f}"),
        ("Annual Cash Flow",       f"${result.annual_cash_flow:,.0f}"),
    ]
    st.dataframe(
        pd.DataFrame(rows, columns=["Item", "Amount"]),
        hide_index=True,
        use_container_width=True,
        height=610,
    )


def render_benchmark_table(result: AnalysisResult) -> None:
    """Metric vs benchmark table with pass/warn/fail indicators."""
    rows = [
        ("Cap Rate",     f"{result.cap_rate:.1f}%",          "≥ 6%",
         benchmark_status(result.cap_rate, config.CAP_RATE_GOOD, config.CAP_RATE_WARN)),
        ("Cash-on-Cash", f"{result.cash_on_cash_return:.1f}%","≥ 8%",
         benchmark_status(result.cash_on_cash_return, config.COC_GOOD, config.COC_WARN)),
        ("GRM",          f"{result.grm:.1f}x",               "≤ 12x",
         benchmark_status(result.grm, config.GRM_GOOD, config.GRM_WARN, higher_better=False)),
        ("DSCR",         f"{result.dscr:.2f}",               "≥ 1.25",
         benchmark_status(result.dscr, config.DSCR_GOOD, config.DSCR_WARN)),
        ("Break-Even",   f"{result.break_even_ratio:.1f}%",  "≤ 80%",
         benchmark_status(result.break_even_ratio, config.BER_GOOD, config.BER_WARN, higher_better=False)),
    ]
    st.dataframe(
        pd.DataFrame(rows, columns=["Metric", "Value", "Target", ""]),
        hide_index=True,
        use_container_width=True,
    )


def render_ai_panel(result: AnalysisResult) -> None:
    """AI recommendation panel with color-coded verdict border."""
    st.subheader("🤖 AI Investment Analysis")
    if result.ai_recommendation.startswith("⚠️") or result.ai_recommendation.startswith("AI"):
        st.warning(result.ai_recommendation)
        return

    rec = result.ai_recommendation
    color = "#4CAF50" if "Acquire" in rec else "#f44336" if "Pass" in rec else "#FF9800"
    st.markdown(
        f'<div style="background:#1c1f2e; border-left:4px solid {color}; '
        f'padding:20px 24px; border-radius:8px; font-size:15px; line-height:1.7;">'
        f'{rec}</div>',
        unsafe_allow_html=True,
    )
