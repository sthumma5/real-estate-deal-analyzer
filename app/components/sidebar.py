"""
Sidebar component — collects all property inputs from the user.
Returns a PropertyInput dataclass and the analyze button state.
"""

import streamlit as st
from app.models import PropertyInput


PROPERTY_TYPES = [
    "Single Family",
    "Multi-Family (2–4 units)",
    "Multi-Family (5+ units)",
    "Industrial / Warehouse",
    "Commercial Office",
    "Mobile Home Park",
]


def render_sidebar() -> tuple:
    """Render sidebar inputs. Returns (PropertyInput, analyze_clicked: bool)."""
    with st.sidebar:
        st.title("⚙️ Property Inputs")

        with st.expander("📍 Property Details", expanded=True):
            address    = st.text_input("Address", placeholder="123 Main St, Tulsa, OK")
            prop_type  = st.selectbox("Property Type", PROPERTY_TYPES)
            price      = st.number_input("Purchase Price ($)", 10_000, 50_000_000, 250_000, 5_000, format="%d")
            year_built = st.number_input("Year Built", 1900, 2025, 2000)
            sqft       = st.number_input("Square Footage", 100, 500_000, 1_500, 50)

        with st.expander("💰 Financing", expanded=True):
            dp_pct = st.slider("Down Payment (%)", 5, 50, 25) / 100
            rate   = st.slider("Interest Rate (%)", 3.0, 14.0, 7.5, 0.125) / 100
            term   = st.selectbox("Loan Term (Years)", [10, 15, 20, 25, 30], index=4)

        with st.expander("📈 Income", expanded=True):
            rent    = st.number_input("Monthly Rent ($)", 0, 500_000, 2_200, 50, format="%d")
            vacancy = st.slider("Vacancy Rate (%)", 0, 30, 5) / 100

        with st.expander("💸 Annual Expenses", expanded=True):
            taxes      = st.number_input("Property Taxes ($)", 0, 500_000, 3_000, 100, format="%d")
            insurance  = st.number_input("Insurance ($)", 0, 100_000, 1_800, 100, format="%d")
            maint      = st.number_input("Maintenance ($)", 0, 100_000, 2_400, 100, format="%d")
            mgmt_pct   = st.slider("Property Management (%)", 0, 20, 8) / 100
            other_exp  = st.number_input("Other Expenses ($)", 0, 100_000, 500, 100, format="%d")

        notes = st.text_area("Deal Notes", placeholder="Motivated seller, roof replaced 2022…")
        btn   = st.button("🔍 Analyze Deal", type="primary", use_container_width=True)

    prop = PropertyInput(
        address=address or "Subject Property",
        property_type=prop_type,
        purchase_price=price,
        down_payment_pct=dp_pct,
        interest_rate=rate,
        loan_term_years=term,
        monthly_rent=rent,
        vacancy_rate=vacancy,
        property_taxes=taxes,
        insurance=insurance,
        maintenance=maint,
        property_mgmt_pct=mgmt_pct,
        other_expenses=other_exp,
        year_built=year_built,
        square_footage=sqft,
        notes=notes or None,
    )
    return prop, btn
