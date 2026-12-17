# Capítulo 11 Etiquetas superpuestas y validación hacia adelante — code 8
def purged_embargoed(n, n_folds, horizon, embargo):
    pos = np.arange(n)
    for test in np.array_split(pos, n_folds):
        lo, hi = test[0], test[-1]
        before = pos < lo - horizon
        after = pos > hi + horizon + embargo
        yield pos[before | after], test
