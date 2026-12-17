# Chapter 5 Getting the Timing Right — code 8
def us_returns_to_next_kr(ret_pct, kr_days):
    """Returns (%) are compounded over the days that pile up."""
    pos = kr_days.searchsorted(ret_pct.index, side="right")
    ok = pos < len(kr_days)
    g = pd.Series(1 + ret_pct.values[ok] / 100, index=kr_days[pos[ok]])
    return (g.groupby(level=0).prod() - 1) * 100
