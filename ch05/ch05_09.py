# 5장 시간을 맞추는 일 — 코드 9
import pandas as pd

# 공표 지연(일). 설명용 예시값이다.
LAG_DAYS = {"trend200": 0, "vix": 0, "nfci": 7, "unrate": 35}

def asof_join(days: pd.DatetimeIndex, feats: dict) -> pd.DataFrame:
    """feats: 이름 -> 기준일 인덱스의 Series.
    각 값은 '기준일 + 지연' 이후에만 보인다."""
    out = pd.DataFrame(index=days)
    for name, s in feats.items():
        seen = s.copy()
        seen.index = seen.index + pd.Timedelta(days=LAG_DAYS[name])
        out[name] = seen.sort_index().reindex(days, method="ffill")
    return out
