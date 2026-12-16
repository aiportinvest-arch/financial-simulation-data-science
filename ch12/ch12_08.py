# 12장 백테스트 엔진 직접 짜기 — 코드 8
idx = pd.bdate_range("2030-01-01", periods=500)      # 가상
ret = pd.Series(np.random.default_rng(0).normal(0, .01, 500), idx)

one = run(pd.Series(1.0, idx), ret)
assert np.allclose(one["net"].iloc[2:], ret.iloc[2:])
assert one["turn"].sum() == 1.0

zero = run(pd.Series(0.0, idx), ret)
assert (zero["net"] == 0).all()
