"""
Shared utilities: environment loading, formatting helpers.
"""

import os
from pathlib import Path


def load_env(path: str = ".env") -> None:
    """
    Load a .env file into os.environ.
    Handles UTF-8, UTF-16, UTF-8-BOM, and Windows CP-1252 encodings.
    Safe to call multiple times (uses setdefault — won't overwrite existing vars).
    """
    p = Path(path)
    if not p.exists():
        return
    for enc in ("utf-8-sig", "utf-16", "utf-8", "cp1252"):
        try:
            for line in p.read_text(encoding=enc).splitlines():
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, _, v = line.partition("=")
                    os.environ.setdefault(k.strip(), v.strip())
            return
        except Exception:
            continue


def fmt_currency(value: float, prefix: str = "$") -> str:
    """Format a number as currency string, e.g. 1234567 → '$1,234,567'."""
    return f"{prefix}{value:,.0f}"


def fmt_pct(value: float, decimals: int = 2) -> str:
    """Format a decimal as percentage string, e.g. 0.065 → '6.50%'."""
    return f"{value:.{decimals}f}%"


def benchmark_status(value: float, good: float, warn: float, higher_better: bool = True) -> str:
    """Return ✅ / ⚠️ / ❌ based on value vs thresholds."""
    if higher_better:
        if value >= good: return "✅"
        if value >= warn: return "⚠️"
        return "❌"
    else:
        if value <= good: return "✅"
        if value <= warn: return "⚠️"
        return "❌"
