# Capítulo 11 Etiquetas superpuestas y validación hacia adelante — code 10
def circular_null(score, label, auc_fn, horizon=21,
                  min_shift=63, n=200, seed=0):
    if min_shift < horizon:
        raise ValueError("el desplazamiento es más corto que el plazo de la etiqueta")
    s = np.asarray(score, float)
    y = np.asarray(label, float)
    ok = ~np.isnan(y)
    s, y = s[ok], y[ok]
    if len(s) <= 2 * min_shift:
        raise ValueError("los datos son cortos para el desplazamiento")
    rng = np.random.default_rng(seed)
    ks = rng.integers(min_shift, len(s) - min_shift, size=n)
    return np.array([auc_fn(y, np.roll(s, k)) for k in ks])
