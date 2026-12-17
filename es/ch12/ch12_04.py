# Capítulo 12 Escribir tu propio motor de backtesting — code 4
import numpy as np

def step_rule(p, hi=0.30, low_weight=0.4):
    """Si la probabilidad pasa de hi, se baja la ponderación."""
    return np.where(p > hi, low_weight, 1.0)

def linear_rule(p, p0=0.10, p1=0.40, floor=0.4):
    """1 hasta p0, floor desde p1, y una recta entre ambos."""
    x = np.clip((p - p0) / (p1 - p0), 0, 1)
    return 1 - x * (1 - floor)
