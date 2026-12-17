# Chapter 15 Trap 3: Costs, Turnover, Regimes — code 6
def diff_interval(net_a, net_b, block=63, n_rep=2000, seed=0):
    """95% interval for the annualized log-return gap."""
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
