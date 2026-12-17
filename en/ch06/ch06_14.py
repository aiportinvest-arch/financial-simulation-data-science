# Chapter 6 A Successful Run Is Not Fresh Data — code 14
import pandas as pd

def asof_went_back(history: pd.DataFrame) -> pd.DataFrame:
    """Rows where an item's reference date is earlier than at the previous check."""
    h = history.sort_values(["name", "checked_on"]).copy()
    h["prev"] = h.groupby("name")["asof"].shift()
    return h[h["asof"] < h["prev"]]
