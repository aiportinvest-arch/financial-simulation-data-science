# Chapter 16 Writing "Not Shown" as a Conclusion — code 1
import numpy as np
from scipy.stats import rankdata

def auc(y, z):
    y = np.asarray(y, bool)
    n1 = y.sum()
    n0 = len(y) - n1
    return (rankdata(z)[y].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)

def circular_shift_test(y, score, min_gap=63):
    """AUC of the true alignment, and its p-value within the distribution of shifted-score AUCs."""
    real = auc(y, score)
    ks = range(min_gap, len(y) - min_gap)
    null = np.array([auc(y, np.roll(score, k)) for k in ks])
    p = (np.sum(null >= real) + 1) / (len(null) + 1)
    return real, np.quantile(null, 0.95), p
