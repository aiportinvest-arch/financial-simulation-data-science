# 5장 시간을 맞추는 일 — 코드 4
import pandas as pd

def split_final(df, close_utc, now_utc, slack="60min"):
    """df.index: 기준일. close_utc: 기준일 -> 마감 시각(UTC).
    확정 행과 미완성 행을 나눠 돌려준다."""
    closes = pd.DatetimeIndex([close_utc[d] for d in df.index])
    final = closes + pd.Timedelta(slack) <= now_utc
    return df[final], df[~final]
