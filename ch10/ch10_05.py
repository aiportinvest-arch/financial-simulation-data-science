# 10장 급락을 어떻게 정의할까 — 코드 5
import numpy as np
import pandas as pd

def crash_label(close: pd.Series, horizon: int,
                drop: float) -> pd.Series:
    """오늘 종가 대비 앞으로 horizon일 안의 최저 종가가
    drop 이하면 1. 마지막 horizon일은 NaN."""
    fwd_min = (close[::-1]
               .rolling(horizon, min_periods=horizon)
               .min()[::-1]
               .shift(-1))
    lab = (fwd_min / close - 1 <= drop).astype(float)
    lab[fwd_min.isna()] = np.nan
    return lab

def count_episodes(lab: pd.Series, gap: int) -> int:
    """1인 날이 gap일 안에 다시 나오면 같은 사건으로 본다."""
    days = np.flatnonzero(lab.fillna(0).to_numpy() == 1)
    if len(days) == 0:
        return 0
    return 1 + int((np.diff(days) > gap).sum())
