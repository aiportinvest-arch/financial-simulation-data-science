# 13장 함정 1 과적합 — 코드 2
import numpy as np

def shift_null(label, score, auc_fn, n_rep=1000, min_gap=63, seed=0):
    """점수를 통째로 밀어 정렬만 깨뜨린 AUC 분포."""
    rng = np.random.default_rng(seed)
    n = len(label)
    ks = rng.integers(min_gap, n - min_gap, size=n_rep)
    return np.array([auc_fn(label, np.roll(score, k)) for k in ks])
