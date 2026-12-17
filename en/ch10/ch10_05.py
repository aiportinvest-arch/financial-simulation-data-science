# Chapter 10 How Do We Define a Crash? — code 5
import numpy as np
import pandas as pd

def crash_label(close: pd.Series, horizon: int,
                drop: float) -> pd.Series:
    """1 if the lowest close within the next horizon days is
    at or below drop versus today's close. Last horizon days are NaN."""
    fwd_min = (close[::-1]
               .rolling(horizon, min_periods=horizon)
               .min()[::-1]
               .shift(-1))
    lab = (fwd_min / close - 1 <= drop).astype(float)
    lab[fwd_min.isna()] = np.nan
    return lab

def count_episodes(lab: pd.Series, gap: int) -> int:
    """A 1-day that recurs within gap days belongs to the same event."""
    days = np.flatnonzero(lab.fillna(0).to_numpy() == 1)
    if len(days) == 0:
        return 0
    return 1 + int((np.diff(days) > gap).sum())
