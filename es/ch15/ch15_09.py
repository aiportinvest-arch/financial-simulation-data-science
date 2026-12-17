# Capítulo 15 Trampa 3: costos, rotación y regímenes — code 9
def sign_count(tab_a, tab_b, col="pérdida estrategia"):
    """Diferencia por régimen (a - b) y número de regímenes en que a fue mejor.
    Como la pérdida es negativa, un valor mayor significa haber perdido menos."""
    d = tab_a[col] - tab_b[col]
    return d.round(1), int((d > 0).sum()), len(d)
