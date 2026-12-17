# Chapter 6 A Successful Run Is Not Fresh Data — code 1
import pandas as pd

def period_end(label: str) -> pd.Timestamp:
    """Convert '2026-10', '2026Q3', '2024' to the last day of the period."""
    if "Q" in label:
        return pd.Period(label, freq="Q").end_time.normalize()
    freq = "M" if "-" in label else "Y"
    return pd.Period(label, freq=freq).end_time.normalize()
