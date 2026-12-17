# Chapter 9 The Automated Check Report — code 4
import numpy as np

def band(history, x, method="inverted_cdf"):
    q01, q05, q95, q99 = np.quantile(
        history, [0.01, 0.05, 0.95, 0.99], method=method)
    if x < q01 or x > q99:
        return "warning"
    if x < q05 or x > q95:
        return "caution"
    return "normal"

def jump(prices, window=63, limit=4.0):
    r = np.diff(np.log(prices))
    if len(r) < window + 1:
        return None                      # not checked
    sigma = r[-window-1:-1].std(ddof=1)  # excludes today's value
    if sigma == 0:
        return None
    return abs(r[-1] / sigma) > limit
