# Chapter 5 Getting the Timing Right — code 9
import pandas as pd

# Release lag (days). Illustrative values.
# Lag 0 is only for values already published before decision time.
# U.S. closes (trend200, vix) go through us_to_next_kr first,
# moved to the next Korean trading day, then come in here.
LAG_DAYS = {"trend200": 0, "vix": 0, "nfci": 7, "unrate": 35}

def asof_join(days: pd.DatetimeIndex, feats: dict) -> pd.DataFrame:
    """feats: name -> Series indexed by reference date.
    Each value is visible from 'reference date + lag' (that day if lag is 0)."""
    out = pd.DataFrame(index=days)
    for name, s in feats.items():
        seen = s.copy()
        seen.index = seen.index + pd.Timedelta(days=LAG_DAYS[name])
        out[name] = seen.sort_index().reindex(days, method="ffill")
    return out
