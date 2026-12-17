# Capítulo 11 Etiquetas superpuestas y validación hacia adelante — code 11
def paired_block_diff(y, s1, s2, auc_fn, L=63, B=1000, seed=0):
    y, s1, s2 = map(np.asarray, (y, s1, s2))
    rng = np.random.default_rng(seed)
    n, out = len(y), []
    for _ in range(B):
        starts = rng.integers(0, n - L + 1, int(np.ceil(n / L)))
        ix = np.concatenate(
            [np.arange(a, a + L) for a in starts])[:n]
        out.append(auc_fn(y[ix], s1[ix]) - auc_fn(y[ix], s2[ix]))
    return np.nanquantile(out, [0.025, 0.5, 0.975])
