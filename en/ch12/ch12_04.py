# Chapter 12 Writing Your Own Backtest Engine — code 4
import numpy as np

def step_rule(p, hi=0.30, low_weight=0.4):
    """Lower the weight when the probability exceeds hi."""
    return np.where(p > hi, low_weight, 1.0)

def linear_rule(p, p0=0.10, p1=0.40, floor=0.4):
    """1 at or below p0, floor at or above p1, a straight line in between."""
    x = np.clip((p - p0) / (p1 - p0), 0, 1)
    return 1 - x * (1 - floor)
