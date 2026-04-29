"""
Central configuration for the Real Estate Deal Analyzer.
All constants, thresholds, and model settings live here.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    # ── App info ──────────────────────────────────────────
    APP_NAME: str    = "Real Estate Deal Analyzer"
    APP_VERSION: str = "1.0.0"
    APP_ICON: str    = "🏢"

    # ── AI settings ───────────────────────────────────────
    AI_MODEL: str       = "llama-3.1-8b-instant"
    AI_MAX_TOKENS: int  = 500
    AI_TEMPERATURE: float = 0.2

    # ── Investment benchmarks ─────────────────────────────
    CAP_RATE_GOOD: float  = 6.0    # %
    CAP_RATE_WARN: float  = 4.0
    COC_GOOD: float       = 8.0    # %
    COC_WARN: float       = 5.0
    GRM_GOOD: float       = 12.0   # x  (lower = better)
    GRM_WARN: float       = 15.0
    DSCR_GOOD: float      = 1.25   # ratio
    DSCR_WARN: float      = 1.0
    BER_GOOD: float       = 80.0   # %  (lower = better)
    BER_WARN: float       = 90.0

    # ── Projection assumptions ────────────────────────────
    RENT_GROWTH_RATE: float    = 0.03   # 3% annual
    EXPENSE_GROWTH_RATE: float = 0.02   # 2% annual
    PROJECTION_YEARS: int      = 10


config = AppConfig()
