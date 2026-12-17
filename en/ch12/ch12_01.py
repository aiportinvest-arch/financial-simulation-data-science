# Chapter 12 Writing Your Own Backtest Engine — code 1
def drifted(w_prev, ret_risk, ret_safe=0.0):
    """The weight set yesterday, after today's price change."""
    risk = w_prev * (1 + ret_risk)
    safe = (1 - w_prev) * (1 + ret_safe)
    return risk / (risk + safe)
