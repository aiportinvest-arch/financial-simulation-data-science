# 6장 수집 성공과 자료 최신은 다르다 — 코드 11
def per_series_lag(df, key, date_col, today, limit):
    last = df.dropna(subset=["value"]).groupby(key)[date_col].max()
    lag = (pd.Timestamp(today) - last).dt.days
    stale = lag[lag > limit].sort_values(ascending=False)
    return int(lag.max()), len(stale) / len(lag), stale
