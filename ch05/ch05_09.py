# 5장 시간을 맞추는 일 — 코드 9
import pandas as pd

# 공표 지연(일). 설명용 예시값이다.
# 지연 0은 판단 시각 전에 이미 공표된 값에만 쓴다.
# 미국 종가(trend200, vix)는 먼저 us_to_next_kr로
# 다음 한국 거래일에 옮긴 뒤 넣는다.
LAG_DAYS = {"trend200": 0, "vix": 0, "nfci": 7, "unrate": 35}

def asof_join(days: pd.DatetimeIndex, feats: dict) -> pd.DataFrame:
    """feats: 이름 -> 기준일 인덱스의 Series.
    각 값은 '기준일 + 지연' 날짜부터 보인다(지연 0이면 그날)."""
    out = pd.DataFrame(index=days)
    for name, s in feats.items():
        seen = s.copy()
        seen.index = seen.index + pd.Timedelta(days=LAG_DAYS[name])
        out[name] = seen.sort_index().reindex(days, method="ffill")
    return out
