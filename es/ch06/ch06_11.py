# Capítulo 6 Que la recolección funcione no significa datos frescos — code 11
def per_series_lag(df, key, date_col, today, limit):
    last = df.dropna(subset=["value"]).groupby(key)[date_col].max()
    lag = (pd.Timestamp(today) - last).dt.days
    stale = lag[lag > limit].sort_values(ascending=False)
    return int(lag.max()), len(stale) / len(lag), stale
