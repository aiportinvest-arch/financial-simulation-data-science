# Capítulo 13 Trampa 1: sobreajuste — code 8
def test_null():
    rng = np.random.default_rng(1)
    y = np.zeros(1000)
    y[200:205] = y[600:605] = 1
    # 1) El AUC de un puntaje perfecto es 1; invertido, 0
    assert auc_fn(y, y) == 1.0
    assert auc_fn(y, -y) == 0.0
    # 2) Un puntaje constante da 0.5
    assert abs(auc_fn(y, np.ones(1000)) - 0.5) < 1e-12
    # 3) Con más candidatos, el umbral no baja
    cuts = [np.quantile(max_null_auc(y, n, auc_fn, n_rep=200), .95)
            for n in (1, 4, 16)]
    assert cuts[0] < cuts[1] < cuts[2]
    # 4) Con la misma seed, el mismo resultado
    a = max_null_auc(y, 2, auc_fn, n_rep=20, seed=3)
    b = max_null_auc(y, 2, auc_fn, n_rep=20, seed=3)
    assert np.array_equal(a, b)
    # 5) La proporción de puntajes aleatorios que supera el umbral ronda el 5%
    cut = np.quantile(max_null_auc(y, 1, auc_fn, n_rep=1000), .95)
    fresh = max_null_auc(y, 1, auc_fn, n_rep=1000, seed=99)
    assert 0.02 < np.mean(fresh > cut) < 0.09
