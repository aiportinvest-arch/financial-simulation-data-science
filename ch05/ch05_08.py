# 5장 시간을 맞추는 일 — 코드 8
def us_returns_to_next_kr(ret_pct, kr_days):
    """수익률(%)은 모인 날들을 복리로 합친다."""
    pos = kr_days.searchsorted(ret_pct.index, side="right")
    ok = pos < len(kr_days)
    g = pd.Series(1 + ret_pct.values[ok] / 100, index=kr_days[pos[ok]])
    return (g.groupby(level=0).prod() - 1) * 100
