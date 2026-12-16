# 11장 겹치는 라벨과 전진 검증 — 코드 12
import pandas as pd

def split_by_known_date(df, test_start):
    """df['known']: 그 행의 라벨이 확정된 날짜."""
    train = df[df["known"] < test_start]
    test = df[df.index >= test_start]
    return train, test
