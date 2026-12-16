# 15장 함정 3 비용·회전·국면 — 코드 6
def diff_interval(net_a, net_b, block=63, n_rep=2000, seed=0):
    """연 환산 로그수익 차이의 95% 구간."""
    rng = np.random.default_rng(seed)
    d = np.log1p(net_a) - np.log1p(net_b)
    n = len(d)
    k = n // block + 1
    out = np.empty(n_rep)
    for r in range(n_rep):
        s = rng.integers(0, n - block, size=k)
        idx = (s[:, None] + np.arange(block)).ravel()[:n]
        out[r] = d[idx].mean() * 252
    return np.quantile(out, [0.025, 0.975])
