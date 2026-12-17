# Capítulo 14 Trampa 2: sesgo de supervivencia y de anticipación — code 10
def read(store, series, day):
    """Serie (period, value) que realmente se podía ver en el momento day."""
    s = store[(store["series"] == series)
              & (store["available_at"] <= day)]
    s = s.sort_values("available_at")
    return s.groupby("period")["value"].last().sort_index()
