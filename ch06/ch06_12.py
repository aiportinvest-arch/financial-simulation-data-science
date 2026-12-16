# 6장 수집 성공과 자료 최신은 다르다 — 코드 12
def missing_series(df, key, expected):
    return sorted(set(expected) - set(df[key].unique()))
