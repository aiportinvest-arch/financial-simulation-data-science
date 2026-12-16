# 10장 급락을 어떻게 정의할까 — 코드 1
import numpy as np
from scipy.stats import rankdata

def auc(y, s):
    y = np.asarray(y)
    n1 = (y == 1).sum()
    n0 = (y == 0).sum()
    if n1 == 0 or n0 == 0:
        return np.nan              # 한 쪽이 없으면 정의되지 않는다
    r = rankdata(s)                # 동점은 평균 순위
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)

def ar1_null(y, phi, n_sim=1000, seed=0):
    rng = np.random.default_rng(seed)
    out = np.empty(n_sim)
    for k in range(n_sim):
        e = rng.standard_normal(len(y))
        s = e.copy()
        for t in range(1, len(y)):
            s[t] = phi * s[t-1] + np.sqrt(1 - phi**2) * e[t]
        out[k] = auc(y, s)
    return out
