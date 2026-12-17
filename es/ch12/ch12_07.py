# Capítulo 12 Escribir tu propio motor de backtesting — code 7
def run_log(target, ret_risk, ret_safe=None,
            cost=0.001, band=0.10, start=0.0):
    idx = target.index
    assert idx.is_monotonic_increasing and idx.equals(ret_risk.index)
    if ret_safe is None:
        ret_safe = pd.Series(0.0, idx)
    w, rows = start, []
    for d in idx:
        r, s = ret_risk[d], ret_safe[d]
        gross = w * r + (1 - w) * s             # ponderación de ayer
        now = drifted(w, r, s)                  # después del cambio de precio
        tg = target[d]
        trade = tg - now if abs(tg - now) > band else 0.0
        w = now + trade                         # ponderación que se usará mañana
        fee = cost * abs(trade)
        rows.append((w, trade, gross, fee, gross - fee))
    cols = ["w", "trade", "gross", "fee", "net"]
    return pd.DataFrame(rows, index=idx, columns=cols)
