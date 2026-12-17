# Capítulo 14 Trampa 2: sesgo de supervivencia y de anticipación — code 9
def universe_on(day, prices, min_history=252):
    """Elige las acciones negociables usando solo los datos hasta ese día."""
    past = prices.loc[:day]
    has_history = past.count() >= min_history
    trading = past.tail(5).notna().any()
    return list(prices.columns[has_history & trading])
