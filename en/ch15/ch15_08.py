# Chapter 15 Trap 3: Costs, Turnover, Regimes — code 8
import pandas as pd

def cost_sweep(target, ret, run, summary,
               costs_bp=(0, 5, 10, 20, 30)):
    """Run the same strategy at different costs.
    Check at how many bp of cost the ranking flips."""
    rows = []
    for c in costs_bp:
        net, turnover = run(target, ret, cost=c / 10_000)
        s = summary(net)
        rows.append({"cost_bp": c, **s, "turnover": turnover})
    return pd.DataFrame(rows).set_index("cost_bp")

def regime_table(net: pd.Series, bh: pd.Series,
                 regimes: dict) -> pd.DataFrame:
    """regimes: {'2008': (peak date, trough date, recovery end date), ...}
    Set the dates in advance based on buy-and-hold,
    and do not move them after seeing the results."""
    def path(r, a, b):
        part = r[(r.index > a) & (r.index <= b)]
        return float((1 + part).prod() - 1) * 100

    out = {}
    for name, (peak, trough, end) in regimes.items():
        out[name] = {
            "strategy loss": path(net, peak, trough),
            "strategy recovery": path(net, trough, end),
            "hold loss": path(bh, peak, trough),
            "hold recovery": path(bh, trough, end),
        }
    return pd.DataFrame(out).T.round(1)
