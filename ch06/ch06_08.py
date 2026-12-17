# 6장 수집 성공과 자료 최신은 다르다 — 코드 8
import pandas as pd

def asof_of(df: pd.DataFrame, value_col: str):
    valid = df[value_col].dropna()
    return None if valid.empty else valid.index.max().date()
