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

def make_label(n_days, n_events, length=5, seed=13):
    """예제 3의 합성 라벨: 서로 붙지 않는 length일 사건 구간 n_events개."""
    rng = np.random.default_rng(seed)
    y = np.zeros(n_days)
    count = 0
    while count < n_events:
        s = rng.integers(0, n_days - length)
        if y[max(s - 1, 0):s + length + 1].sum() == 0:
            y[s:s + length] = 1
            count += 1
    return y

# 예제 3의 표를 다시 만든다(몇십 초 걸린다)
y3 = make_label(2000, 12)
for n in (1, 4, 12, 60):
    sm = max_null_auc(y3, n, auc_fn)              # 21일 평활
    wn = max_null_auc(y3, n, auc_fn, smooth=1)    # 백색잡음
    print(n, round(np.median(sm), 3), round(np.quantile(sm, .95), 3),
          round(np.quantile(wn, .95), 3))
