# Chapter 14 Trap 2: Survivorship and Look-Ahead Bias — code 9
def universe_on(day, prices, min_history=252):
    """Pick tradable stocks using only data up to that day."""
    past = prices.loc[:day]
    has_history = past.count() >= min_history
    trading = past.tail(5).notna().any()
    return list(prices.columns[has_history & trading])
