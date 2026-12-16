# 13장 함정 1 과적합 — 코드 8
def test_null():
    rng = np.random.default_rng(1)
    y = np.zeros(1000)
    y[200:205] = y[600:605] = 1
    # 1) 완벽한 점수의 AUC는 1, 뒤집으면 0
    assert auc_fn(y, y) == 1.0
    assert auc_fn(y, -y) == 0.0
    # 2) 상수 점수는 0.5
    assert abs(auc_fn(y, np.ones(1000)) - 0.5) < 1e-12
    # 3) 후보가 늘면 문턱은 내려가지 않는다
    cuts = [np.quantile(max_null_auc(y, n, auc_fn, n_rep=200), .95)
            for n in (1, 4, 16)]
    assert cuts[0] < cuts[1] < cuts[2]
    # 4) 같은 seed면 같은 결과
    a = max_null_auc(y, 2, auc_fn, n_rep=20, seed=3)
    b = max_null_auc(y, 2, auc_fn, n_rep=20, seed=3)
    assert np.array_equal(a, b)
    # 5) 무작위 점수가 문턱을 넘는 비율은 5% 근처
    cut = np.quantile(max_null_auc(y, 1, auc_fn, n_rep=1000), .95)
    fresh = max_null_auc(y, 1, auc_fn, n_rep=1000, seed=99)
    assert 0.02 < np.mean(fresh > cut) < 0.09
