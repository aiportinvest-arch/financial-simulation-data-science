# 12장 백테스트 엔진 직접 짜기 — 코드 9
def check_no_lookahead(make_target, price, cut=252):
    full = make_target(price)
    part = make_target(price.iloc[:-cut])
    pd.testing.assert_series_equal(full.iloc[:-cut], part)
