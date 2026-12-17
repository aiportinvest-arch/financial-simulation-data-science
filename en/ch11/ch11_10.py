# Chapter 11 Overlapping Labels and Walk-Forward Validation — code 10
def circular_null(score, label, auc_fn, horizon=21,
                  min_shift=63, n=200, seed=0):
    if min_shift < horizon:
        raise ValueError("shift is shorter than the label horizon")
    s = np.asarray(score, float)
    y = np.asarray(label, float)
    ok = ~np.isnan(y)
    s, y = s[ok], y[ok]
    if len(s) <= 2 * min_shift:
        raise ValueError("data is too short for the shift")
    rng = np.random.default_rng(seed)
    ks = rng.integers(min_shift, len(s) - min_shift, size=n)
    return np.array([auc_fn(y, np.roll(s, k)) for k in ks])
