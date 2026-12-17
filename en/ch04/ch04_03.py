# Chapter 4 Gaps in Korean Market Data — code 3
import numpy as np

def tracking(proxy_ret, index_ret, window=60):
    """Daily difference, cumulative difference, annualized tracking error over the last window days."""
    p, i = np.asarray(proxy_ret), np.asarray(index_ret)
    d = p - i
    cum = np.prod(1 + p) - np.prod(1 + i)
    te = d[-window:].std(ddof=1) * np.sqrt(252)
    return d, cum, te
