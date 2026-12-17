# Chapter 6 A Successful Run Is Not Fresh Data — code 16
import pandas as pd

def repeated_tail(s: pd.Series) -> int:
    """How many times in a row the last value repeats at the end."""
    v = s.dropna()
    if v.empty:
        return 0
    same = v.eq(v.iloc[-1])[::-1]
    return int(same.cumprod().sum())
