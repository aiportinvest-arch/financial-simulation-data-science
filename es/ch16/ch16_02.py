# Capítulo 16 Escribir «no demostrado» como conclusión — code 2
def interval_verdict(low, high, delta):
    """Intervalo [low, high] de la diferencia (candidato - actual) y margen ignorable delta."""
    if low > delta:
        return "evaluar adopción"
    if high < 0 and low < -delta:
        return "peor"
    if -delta < low and high < delta:
        return "sin efecto"
    return "no demostrado"
