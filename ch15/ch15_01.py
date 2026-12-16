# 15장 함정 3 비용·회전·국면 — 코드 1
import numpy as np

def rebalance(prev_w, asset_ret, target_w, cost_bp=10):
    """흘러간 비중을 구한 뒤 목표까지의 회전과 순수익을 낸다."""
    prev_w = np.asarray(prev_w, float)
    grown = prev_w * (1 + np.asarray(asset_ret, float))
    cash = 1 - prev_w.sum()
    total = grown.sum() + cash
    drifted = grown / total
    turnover = np.abs(np.asarray(target_w) - drifted).sum()
    net = total - 1 - turnover * cost_bp / 10_000
    return net, turnover, drifted
