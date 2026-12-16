# 11장 겹치는 라벨과 전진 검증 — 코드 10
def circular_null(score, label, auc_fn, horizon=21,
                  min_shift=63, n=200, seed=0):
    if min_shift < horizon:
        raise ValueError("이동 폭이 라벨 기간보다 짧다")
    s = np.asarray(score, float)
    y = np.asarray(label, float)
    ok = ~np.isnan(y)
    s, y = s[ok], y[ok]
    if len(s) <= 2 * min_shift:
        raise ValueError("자료가 이동 폭에 비해 짧다")
    rng = np.random.default_rng(seed)
    ks = rng.integers(min_shift, len(s) - min_shift, size=n)
    return np.array([auc_fn(y, np.roll(s, k)) for k in ks])
