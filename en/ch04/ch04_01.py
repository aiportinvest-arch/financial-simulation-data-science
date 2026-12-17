# Chapter 4 Gaps in Korean Market Data — code 1
def require(df, name, min_rows, cols, last_at_least=None):
    """Check that the table we received has a usable shape."""
    if df is None or len(df) < min_rows:
        n = 0 if df is None else len(df)
        raise ValueError(f"{name}: rows {n} < {min_rows}")
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise ValueError(f"{name}: missing columns {missing}")
    if last_at_least is not None and df.index.max() < last_at_least:
        raise ValueError(f"{name}: last date {df.index.max()}")
    return df
