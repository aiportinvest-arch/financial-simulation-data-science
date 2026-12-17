# 6장 수집 성공과 자료 최신은 다르다 — 코드 14
import pandas as pd

def asof_went_back(history: pd.DataFrame) -> pd.DataFrame:
    """항목별로 기준일이 이전 점검보다 과거가 된 행."""
    h = history.sort_values(["name", "checked_on"]).copy()
    h["prev"] = h.groupby("name")["asof"].shift()
    return h[h["asof"] < h["prev"]]
