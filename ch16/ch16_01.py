# 16장 입증 못 함을 결론으로 쓰기 — 코드 1
import numpy as np
from scipy.stats import rankdata

def auc(y, z):
    y = np.asarray(y, bool)
    n1 = y.sum()
    n0 = len(y) - n1
    return (rankdata(z)[y].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)

def circular_shift_test(y, score, min_gap=63):
    """정렬된 AUC와, 점수를 민 AUC 분포에서의 p값."""
    real = auc(y, score)
    ks = range(min_gap, len(y) - min_gap)
    null = np.array([auc(y, np.roll(score, k)) for k in ks])
    p = (np.sum(null >= real) + 1) / (len(null) + 1)
    return real, np.quantile(null, 0.95), p
