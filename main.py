"""
Real Estate Deal Analyzer — Streamlit entry point.
Run with: streamlit run main.py
"""

import json
import os
from datetime import datetime

import streamlit as st

from app.ai_engine import AIEngine
from app.calculator import analyze_property
from app.components.charts import cashflow_projection_chart, deal_score_gauge, expense_breakdown_chart
from app.components.metrics import render_ai_panel, render_benchmark_table, render_breakdown_table, render_kpi_strip
from app.components.sidebar import render_sidebar
from app.config import config
from app.utils import load_env

# ── Bootstrap ─────────────────────────────────────────────
load_env()

st.set_page_config(
    page_title=config.APP_NAME,
    page_icon=config.APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    [data-testid="stMetricValue"] { font-size: 1.6rem; font-weight: 700; }
    .deal-score { font-size: 56px; font-weight: 800; text-align: center; }
    .score-a { color: #4CAF50; }
    .score-b { color: #8BC34A; }
    .score-c { color: #FF9800; }
    .score-d { color: #f44336; }
</style>
""", unsafe_allow_html=True)


def _score_css(s: int) -> str:
    if s >= 8: return "score-a"
    if s >= 6: return "score-b"
    if s >= 4: return "score-c"
    return "score-d"


def _build_ai_engine():
    try:
        return AIEngine()
    except EnvironmentError:
        return None


def render_results(result, prop) -> None:
    render_kpi_strip(result)
    st.divider()

    left, center, right = st.columns([1.1, 0.9, 1.2])

    with left:
        st.subheader("📋 Deal Breakdown")
        render_breakdown_table(result, prop)

    with center:
        st.subheader("🏆 Deal Score")
        css = _score_css(result.deal_score)
        st.markdown(
            f'<div class="deal-score {css}">{result.deal_score}'
            f'<span style="font-size:28px">/10</span></div>',
            unsafe_allow_html=True,
        )
        st.plotly_chart(deal_score_gauge(result.deal_score), use_container_width=True)
        st.subheader("📊 Benchmarks")
        render_benchmark_table(result)

    with right:
        st.subheader("📈 10-Year Cash Flow Projection")
        st.plotly_chart(cashflow_projection_chart(result), use_container_width=True)
        st.subheader("🥧 Expense Breakdown")
        st.plotly_chart(expense_breakdown_chart(result, prop), use_container_width=True)

    st.divider()
    render_ai_panel(result)

    st.divider()
    col, _ = st.columns([1, 3])
    with col:
        export = {
            "timestamp": datetime.now().isoformat(),
            "property":  prop.__dict__,
            "results":   {k: v for k, v in result.__dict__.items() if k != "projected_cash_flows"},
        }
        st.download_button(
            "📥 Export Analysis (JSON)",
            data=json.dumps(export, indent=2),
            file_name=f"deal_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
            mime="application/json",
        )


def main() -> None:
    st.title(f"{config.APP_ICON} {config.APP_NAME}")
    st.caption(f"v{config.APP_VERSION} — AI-powered investment analysis for residential, industrial, and commercial properties")

    prop, btn = render_sidebar()

    if btn:
        ai = _build_ai_engine()
        if not ai:
            st.warning("⚠️ GROQ_API_KEY not found in .env — financial metrics will still calculate, but AI scoring is disabled.")
        with st.spinner("Running financial analysis + AI recommendation…"):
            result = analyze_property(prop, ai_engine=ai)
        st.session_state["result"] = result
        st.session_state["prop"]   = prop

    if "result" in st.session_state:
        render_results(st.session_state["result"], st.session_state["prop"])
    else:
        st.info("👈  Fill in the property details on the left and click **Analyze Deal** to get started.")
        c1, c2, c3 = st.columns(3)
        c1.markdown("### 📊 Financial Metrics\nCap Rate, Cash-on-Cash, NOI, GRM, DSCR, Break-Even — calculated instantly.")
        c2.markdown("### 🤖 AI Analysis\nGroq AI scores your deal 1–10 and delivers an Acquire / Negotiate / Pass verdict.")
        c3.markdown("### 📈 10-Year Projection\n3% rent growth and 2% expense inflation modeled automatically.")


if __name__ == "__main__":
    main()
