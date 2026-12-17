# Chapter 5 Getting the Timing Right — code 12
import pandas as pd

def check_no_lookahead(rows: pd.DataFrame) -> pd.DataFrame:
    """rows columns: name, ref, visible_at, decided_at (all UTC).
    Return rows that used a value that became visible after decision time."""
    bad = rows[rows["visible_at"] > rows["decided_at"]]
    return bad[["name", "ref", "visible_at", "decided_at"]]
