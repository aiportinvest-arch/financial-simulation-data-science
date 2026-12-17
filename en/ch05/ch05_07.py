# Chapter 5 Getting the Timing Right — code 7
import pandas as pd

def us_to_next_kr(us: pd.Series,
                  kr_days: pd.DatetimeIndex) -> pd.Series:
    """A U.S. close on day D is used from the first Korean trading day after D."""
    pos = kr_days.searchsorted(us.index, side="right")
    ok = pos < len(kr_days)
    return pd.Series(us.values[ok],
                     index=kr_days[pos[ok]]).groupby(level=0).last()
