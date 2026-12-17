# Chapter 15 Trap 3: Costs, Turnover, Regimes — code 9
def sign_count(tab_a, tab_b, col="strategy loss"):
    """Per-regime difference (a - b) and the number of regimes where a did better.
    Losses are negative, so a larger value means a smaller loss."""
    d = tab_a[col] - tab_b[col]
    return d.round(1), int((d > 0).sum()), len(d)
