# Capítulo 13 Trampa 1: sobreajuste — code 6
import numpy as np

def holm(p, alpha=0.05):
    order = np.argsort(p)
    keep = np.zeros(len(p), dtype=bool)
    for k, i in enumerate(order):
        if p[i] > alpha / (len(p) - k):
            break
        keep[i] = True
    return keep

def bh(p, alpha=0.05):
    order = np.argsort(p)
    m = len(p)
    ok = np.asarray(p)[order] <= alpha * np.arange(1, m + 1) / m
    keep = np.zeros(m, dtype=bool)
    if ok.any():
        keep[order[:np.max(np.where(ok)[0]) + 1]] = True
    return keep
