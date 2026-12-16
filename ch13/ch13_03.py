# 13장 함정 1 과적합 — 코드 3
import numpy as np
from scipy.stats import rankdata

def auc_fn(y, z):
    y = np.asarray(y) == 1
    n1 = y.sum()
    n0 = len(y) - n1
    r1 = rankdata(z)[y].sum()
    return (r1 - n1 * (n1 + 1) / 2) / (n1 * n0)

def max_null_auc(label, n_candidates, auc_fn,
                 n_rep=300, smooth=21, seed=0):
    """후보 n개를 무작위로 만든 뒤 그 가운데 최고 AUC의 분포.
    smooth일 이동평균으로 무작위 신호도 천천히 움직이게 만든다."""
    rng = np.random.default_rng(seed)
    y = np.asarray(label, dtype=float)
    ok = ~np.isnan(y)
    y = y[ok]
    kernel = np.ones(smooth) / smooth
    best = np.empty(n_rep)
    for r in range(n_rep):
        aucs = []
        for _ in range(n_candidates):
            raw = rng.standard_normal(len(y) + smooth)
            z = np.convolve(raw, kernel, "valid")[:len(y)]
            aucs.append(auc_fn(y, z))
        best[r] = max(aucs)
    return best

def verdict(model_auc, null_best, level=0.95):
    cut = np.quantile(null_best, level)
    if model_auc > cut:
        return "기준 통과"
    return f"입증 못 함(기준 {cut:.2f})"
