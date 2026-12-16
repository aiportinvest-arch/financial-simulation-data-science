# 13장 함정 1 과적합 — 코드 5
def diff_bootstrap(y, s_a, s_b, block=63, n_rep=1000, seed=0):
    """블록 부트스트랩으로 AUC(a) - AUC(b)의 구간을 구한다."""
    rng = np.random.default_rng(seed)
    n = len(y)
    out = []
    while len(out) < n_rep:
        starts = rng.integers(0, n - block, size=n // block + 1)
        idx = np.concatenate(
            [np.arange(s, s + block) for s in starts])[:n]
        if y[idx].sum() < 1:
            continue
        out.append(auc_fn(y[idx], s_a[idx]) - auc_fn(y[idx], s_b[idx]))
    return np.quantile(out, [0.025, 0.5, 0.975])
