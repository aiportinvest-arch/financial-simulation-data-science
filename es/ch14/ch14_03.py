# Capítulo 14 Trampa 2: sesgo de supervivencia y de anticipación — code 3
def as_of(store, day):
    """Reconstruye el valor de cada mes de referencia usando solo lo recibido hasta day."""
    seen = store[store["seen_at"] <= day]
    seen = seen.sort_values("seen_at")
    return seen.groupby("period")["value"].last()
