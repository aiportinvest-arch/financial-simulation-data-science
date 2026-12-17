# 6장 수집 성공과 자료 최신은 다르다 — 코드 16
import pandas as pd

def repeated_tail(s: pd.Series) -> int:
    """마지막 값이 끝에서 몇 번 연속 같은지."""
    v = s.dropna()
    if v.empty:
        return 0
    same = v.eq(v.iloc[-1])[::-1]
    return int(same.cumprod().sum())
