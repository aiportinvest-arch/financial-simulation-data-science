# 6장 수집 성공과 자료 최신은 다르다 — 코드 1
import pandas as pd

def period_end(label: str) -> pd.Timestamp:
    """'2026-10', '2026Q3', '2024' 를 기간의 마지막 날로 바꾼다."""
    if "Q" in label:
        return pd.Period(label, freq="Q").end_time.normalize()
    freq = "M" if "-" in label else "Y"
    return pd.Period(label, freq=freq).end_time.normalize()
