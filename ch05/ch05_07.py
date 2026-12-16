# 5장 시간을 맞추는 일 — 코드 7
import pandas as pd

def us_to_next_kr(us: pd.Series,
                  kr_days: pd.DatetimeIndex) -> pd.Series:
    """미국 D일 종가는 한국 D+1 이후 첫 거래일부터 쓴다."""
    pos = kr_days.searchsorted(us.index, side="right")
    ok = pos < len(kr_days)
    return pd.Series(us.values[ok],
                     index=kr_days[pos[ok]]).groupby(level=0).last()
