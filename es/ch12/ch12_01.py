# Capítulo 12 Escribir tu propio motor de backtesting — code 1
def drifted(w_prev, ret_risk, ret_safe=0.0):
    """Valor que toma la ponderación fijada ayer después del cambio de precio de hoy."""
    risk = w_prev * (1 + ret_risk)
    safe = (1 - w_prev) * (1 + ret_safe)
    return risk / (risk + safe)
