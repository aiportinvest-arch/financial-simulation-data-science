# 14장 함정 2 생존자·선행 편향 — 코드 9
def universe_on(day, prices, min_history=252):
    """그날까지의 자료만으로 거래 가능한 종목을 고른다."""
    past = prices.loc[:day]
    has_history = past.count() >= min_history
    trading = past.tail(5).notna().any()
    return list(prices.columns[has_history & trading])
