# Capítulo 10 ¿Cómo definir una caída brusca? — code 3
def shift_null_auc(score, lab, auc_fn, n=500,
                   min_shift=63, seed=0):
    rng = np.random.default_rng(seed)
    s = np.asarray(score, float)
    y = np.asarray(lab, float)
    ok = ~np.isnan(y)
    s, y = s[ok], y[ok]
    ks = rng.integers(min_shift, len(s) - min_shift, size=n)
    return np.array([auc_fn(y, np.roll(s, k)) for k in ks])

def p_value(real, null):
    return (1 + (null >= real).sum()) / (1 + len(null))
