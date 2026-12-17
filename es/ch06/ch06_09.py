# Capítulo 6 Que la recolección funcione no significa datos frescos — code 9
def looks_truncated(rows, limit):
    """Si el número de filas recibidas es igual al tope, puede que se haya cortado el final."""
    return len(rows) >= limit
