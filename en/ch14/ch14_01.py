# Chapter 14 Trap 2: Survivorship and Look-Ahead Bias — code 1
def bias_report(returns, members_pit, members_last):
    """returns: date x stock returns. members_*: True/False tables of the same shape."""
    out = {}
    for name, m in (("pit", members_pit), ("last", members_last)):
        r = returns.where(m).mean(axis=1).fillna(0)
        eq = (1 + r).cumprod()
        out[name] = dict(total=eq.iloc[-1] - 1,
                         mdd=(eq / eq.cummax() - 1).min())
    out["gap_total"] = out["last"]["total"] - out["pit"]["total"]
    out["gap_mdd"] = out["last"]["mdd"] - out["pit"]["mdd"]
    return out
