# 4장 한국 시장 데이터의 빈틈 — 코드 1
def require(df, name, min_rows, cols, last_at_least=None):
    """받은 표가 쓸 수 있는 모양인지 확인한다."""
    if df is None or len(df) < min_rows:
        n = 0 if df is None else len(df)
        raise ValueError(f"{name}: 행 {n} < {min_rows}")
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise ValueError(f"{name}: 열 없음 {missing}")
    if last_at_least is not None and df.index.max() < last_at_least:
        raise ValueError(f"{name}: 마지막 날짜 {df.index.max()}")
    return df
