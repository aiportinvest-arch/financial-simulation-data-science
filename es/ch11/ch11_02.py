# Capítulo 11 Etiquetas superpuestas y validación hacia adelante — code 2
import numpy as np

def block_bootstrap(y, s, auc_fn, L=63, B=1000, seed=0):
    y, s = np.asarray(y), np.asarray(s)
    rng = np.random.default_rng(seed)
    n, out = len(y), []
    for _ in range(B):
        starts = rng.integers(0, n - L + 1, int(np.ceil(n / L)))
        ix = np.concatenate(
            [np.arange(a, a + L) for a in starts])[:n]
        out.append(auc_fn(y[ix], s[ix]))
    return np.nanquantile(out, [0.025, 0.975])
