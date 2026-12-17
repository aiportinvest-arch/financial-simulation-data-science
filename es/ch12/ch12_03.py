# Capítulo 12 Escribir tu propio motor de backtesting — code 3
def ce_annual(net, gamma=3.0):
    ce = np.mean((1 + net) ** (1 - gamma)) ** (1 / (1 - gamma))
    return ce ** 252 - 1

def paired_ce_diff(a, b, L=63, B=1000, seed=0):
    a, b = np.asarray(a), np.asarray(b)
    rng = np.random.default_rng(seed)
    n, out = len(a), []
    for _ in range(B):
        st = rng.integers(0, n - L + 1, int(np.ceil(n / L)))
        ix = np.concatenate([np.arange(i, i + L) for i in st])[:n]
        out.append(ce_annual(a[ix]) - ce_annual(b[ix]))
    return np.quantile(out, [0.025, 0.5, 0.975])
