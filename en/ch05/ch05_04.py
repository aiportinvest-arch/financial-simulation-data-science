# Chapter 5 Getting the Timing Right — code 4
import pandas as pd

def split_final(df, close_utc, now_utc, slack="60min"):
    """df.index: reference date. close_utc: reference date -> close time (UTC).
    Return final rows and unfinished rows separately."""
    closes = pd.DatetimeIndex([close_utc[d] for d in df.index])
    final = closes + pd.Timedelta(slack) <= now_utc
    return df[final], df[~final]
