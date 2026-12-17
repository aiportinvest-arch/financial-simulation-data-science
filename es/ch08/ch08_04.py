# Capítulo 8 Coherencia entre despliegue y respaldo — code 4
def stalled(remaining, k=3):
    """remaining: cantidad pendiente en orden de fechas. Verdadero si al final no baja k veces seguidas."""
    if len(remaining) <= k or remaining[-1] == 0:
        return False
    tail = remaining[-(k + 1):]
    return all(b >= a for a, b in zip(tail, tail[1:]))
