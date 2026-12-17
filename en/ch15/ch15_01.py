# Chapter 15 Trap 3: Costs, Turnover, Regimes — code 1
import numpy as np

def rebalance(prev_w, asset_ret, target_w, cost_bp=10):
    """Find the drifted weights, then return turnover to the target and net return."""
    prev_w = np.asarray(prev_w, float)
    grown = prev_w * (1 + np.asarray(asset_ret, float))
    cash = 1 - prev_w.sum()
    total = grown.sum() + cash
    drifted = grown / total
    turnover = np.abs(np.asarray(target_w) - drifted).sum()
    net = total - 1 - turnover * cost_bp / 10_000
    return net, turnover, drifted
