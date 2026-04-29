"""
AI Engine — wraps Groq API calls.
Isolated from UI and financial logic; swappable for any LLM provider.
"""

import logging
import os

from groq import Groq

from app.config import config

logger = logging.getLogger(__name__)


class AIEngine:
    """Handles all LLM communication for deal analysis."""

    _PROMPT_TEMPLATE = """You are a seasoned real estate investment analyst at a $100M+ firm.
Evaluate this deal and give a concise, actionable recommendation.

PROPERTY: {address}
Type: {property_type}
Purchase Price: ${purchase_price:,.0f}
Down Payment: {dp_pct:.0f}%  (${dp_dollars:,.0f})
Monthly Rent: ${monthly_rent:,.0f}

KEY METRICS:
• Cap Rate:           {cap_rate:.2f}%
• Cash-on-Cash:       {cash_on_cash:.2f}%
• Monthly Cash Flow:  ${monthly_cash_flow:,.0f}
• Annual Cash Flow:   ${annual_cash_flow:,.0f}
• NOI:                ${noi:,.0f}
• DSCR:               {dscr:.2f}
• GRM:                {grm:.1f}x
• Break-Even Ratio:   {break_even_ratio:.1f}%
{notes_line}

Provide:
1. A deal SCORE from 1-10 (10 = exceptional)
2. A 3-4 sentence ANALYSIS covering: deal quality, key strengths, key risks, verdict — Acquire / Negotiate / Pass

Format EXACTLY as:
SCORE: [number]
ANALYSIS: [your analysis here]"""

    def __init__(self, api_key: str | None = None):
        key = api_key or os.getenv("GROQ_API_KEY")
        if not key:
            raise EnvironmentError("GROQ_API_KEY is not set.")
        self._client = Groq(api_key=key)

    def analyze_deal(self, prop, metrics: dict) -> tuple[str, int]:
        """
        Call the LLM and return (analysis_text, score).
        Returns a safe fallback tuple on any error.
        """
        prompt = self._PROMPT_TEMPLATE.format(
            address=prop.address,
            property_type=prop.property_type,
            purchase_price=prop.purchase_price,
            dp_pct=prop.down_payment_pct * 100,
            dp_dollars=prop.down_payment,
            monthly_rent=prop.monthly_rent,
            notes_line=f"Notes: {prop.notes}" if prop.notes else "",
            **metrics,
        )

        try:
            response = self._client.chat.completions.create(
                model=config.AI_MODEL,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=config.AI_MAX_TOKENS,
                temperature=config.AI_TEMPERATURE,
            )
            return self._parse_response(response.choices[0].message.content)
        except Exception as exc:
            logger.error("AIEngine.analyze_deal failed: %s", exc)
            return f"AI analysis unavailable: {exc}", 0

    @staticmethod
    def _parse_response(text: str) -> tuple[str, int]:
        """Extract score and analysis from structured LLM output."""
        parts = text.strip().split("\n", 1)
        score_raw = parts[0].replace("SCORE:", "").strip()
        try:
            score = max(1, min(10, int(score_raw)))
        except ValueError:
            score = 5
        analysis = parts[1].replace("ANALYSIS:", "").strip() if len(parts) > 1 else text
        return analysis, score
