# Chapter 12 Writing Your Own Backtest Engine — code 9
def check_no_lookahead(make_target, price, cut=252):
    full = make_target(price)
    part = make_target(price.iloc[:-cut])
    pd.testing.assert_series_equal(full.iloc[:-cut], part)
