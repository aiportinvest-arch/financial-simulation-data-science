# Chapter 12 Writing Your Own Backtest Engine — code 5
import numpy as np
import pandas as pd

COST = 0.0010   # 10bp per unit of turnover
BAND = 0.10     # no trade if target and current differ by less than this

def run(target: pd.Series, ret: pd.Series,
        start: float = 0.0) -> pd.DataFrame:
    """target: risky-asset target weight set at the end of each day (0-1),
    ret: daily return of the risky asset, start: weight before the first day.
    Simple version with the safe asset's return set to 0."""
    target, ret = target.align(ret, join="inner")   # alignment
    w = np.zeros(len(target))
    prev = start
    for t in range(len(target)):                     # band
        gap = target.iloc[t] - prev
        w[t] = target.iloc[t] if abs(gap) > BAND else prev
        prev = w[t]
    w = pd.Series(w, index=target.index)
    held = w.shift(1).fillna(start)                  # yesterday's weight
    turn = (w - held).abs()                          # turnover
    gross = held * ret            # yesterday's weight earns today's return
    net = gross - COST * turn                        # cost
    return pd.DataFrame({"w": w, "turn": turn, "net": net})

def summary(net: pd.Series, gamma: float = 3.0) -> dict:
    eq = (1 + net).cumprod()
    years = len(net) / 252
    cagr = eq.iloc[-1] ** (1 / years) - 1
    mdd = (eq / eq.cummax() - 1).min()
    # certainty equivalent: based on power utility, annualized
    ce = (np.mean((1 + net) ** (1 - gamma))) ** (1 / (1 - gamma)) - 1
    return {"cagr": cagr, "mdd": mdd, "ce": (1 + ce) ** 252 - 1}
