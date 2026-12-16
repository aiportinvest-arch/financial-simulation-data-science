# 14장 함정 2 생존자·선행 편향 — 코드 1
def bias_report(returns, members_pit, members_last):
    """returns: 날짜 x 종목 수익률. members_*: 같은 모양의 참/거짓 표."""
    out = {}
    for name, m in (("pit", members_pit), ("last", members_last)):
        r = returns.where(m).mean(axis=1).fillna(0)
        eq = (1 + r).cumprod()
        out[name] = dict(total=eq.iloc[-1] - 1,
                         mdd=(eq / eq.cummax() - 1).min())
    out["gap_total"] = out["last"]["total"] - out["pit"]["total"]
    out["gap_mdd"] = out["last"]["mdd"] - out["pit"]["mdd"]
    return out
