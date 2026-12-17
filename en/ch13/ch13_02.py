# Chapter 13 Trap 1: Overfitting — code 2
import numpy as np

def shift_null(label, score, auc_fn, n_rep=1000, min_gap=63, seed=0):
    """AUC distribution after shifting the whole score to break only the alignment."""
    rng = np.random.default_rng(seed)
    n = len(label)
    ks = rng.integers(min_gap, n - min_gap, size=n_rep)
    return np.array([auc_fn(label, np.roll(score, k)) for k in ks])
