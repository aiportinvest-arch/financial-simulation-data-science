# Chapter 15 Trap 3: Costs, Turnover, Regimes — code 4
import numpy as np

def whipsaws(w, k=10, eps=1e-9):
    """Number of times the weight was cut and raised again within k trading days."""
    d = np.diff(np.asarray(w, dtype=float))
    n = 0
    for i in np.where(d < -eps)[0]:
        if (d[i + 1:i + 1 + k] > eps).any():
            n += 1
    return n
