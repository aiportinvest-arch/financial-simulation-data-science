# Chapter 14 Trap 2: Survivorship and Look-Ahead Bias — code 2
import pandas as pd

def to_intervals(snapshots):
    """snapshots: {date: set of stock codes}. Builds a table of addition/deletion intervals."""
    rows, open_ = [], {}
    for day in sorted(snapshots):
        now = snapshots[day]
        for c in now - open_.keys():
            open_[c] = day
        for c in list(open_.keys() - now):
            rows.append((c, open_.pop(c), day))
    rows += [(c, s, pd.NaT) for c, s in open_.items()]
    return pd.DataFrame(rows, columns=["code", "start", "end"])
