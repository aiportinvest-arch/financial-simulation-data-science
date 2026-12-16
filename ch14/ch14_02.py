# 14장 함정 2 생존자·선행 편향 — 코드 2
import pandas as pd

def to_intervals(snapshots):
    """snapshots: {날짜: 종목 코드 집합}. 편입·편출 구간표를 만든다."""
    rows, open_ = [], {}
    for day in sorted(snapshots):
        now = snapshots[day]
        for c in now - open_.keys():
            open_[c] = day
        for c in list(open_.keys() - now):
            rows.append((c, open_.pop(c), day))
    rows += [(c, s, pd.NaT) for c, s in open_.items()]
    return pd.DataFrame(rows, columns=["code", "start", "end"])
