# Capítulo 14 Trampa 2: sesgo de supervivencia y de anticipación — code 1
def bias_report(returns, members_pit, members_last):
    """returns: rendimientos fecha x acción. members_*: tablas de verdadero/falso con la misma forma."""
    out = {}
    for name, m in (("pit", members_pit), ("last", members_last)):
        r = returns.where(m).mean(axis=1).fillna(0)
        eq = (1 + r).cumprod()
        out[name] = dict(total=eq.iloc[-1] - 1,
                         mdd=(eq / eq.cummax() - 1).min())
    out["gap_total"] = out["last"]["total"] - out["pit"]["total"]
    out["gap_mdd"] = out["last"]["mdd"] - out["pit"]["mdd"]
    return out
