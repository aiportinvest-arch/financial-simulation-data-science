# Chapter 14 Trap 2: Survivorship and Look-Ahead Bias — code 6
import pandas as pd

def as_known(values: pd.DataFrame,
             trade_days: pd.DatetimeIndex) -> pd.Series:
    """values: 'period' (reference date), 'released' (release date), 'value' columns.
    For each trading day, returns only the latest value for the most recent reference date released by then."""
    v = values.sort_values(["released", "period"])
    v = v[v["period"] == v["period"].cummax()]   # drop late corrections to older periods
    days = pd.DataFrame({"day": trade_days})
    out = pd.merge_asof(days, v, left_on="day", right_on="released",
                        direction="backward")
    return out.set_index("day")["value"]

def members_on(day, membership: pd.DataFrame) -> list:
    """membership: 'code', 'start', 'end' columns (empty end means still included).
    Returns only the stocks actually in the index that day."""
    m = membership
    alive = (m["start"] <= day) & (m["end"].isna() | (m["end"] > day))
    return m.loc[alive, "code"].tolist()

def leak_check(signal: pd.Series, future_ret: pd.Series) -> float:
    """Correlation with the 'same day' return minus correlation with the next day's."""
    same = signal.corr(future_ret)
    nxt = signal.corr(future_ret.shift(-1))
    return same - nxt
