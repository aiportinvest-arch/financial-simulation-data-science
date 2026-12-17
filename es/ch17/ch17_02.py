# Capítulo 17 El nombre de una métrica cambia el resultado — code 2
import numpy as np
import pandas as pd

def depletion_metrics(balance, start_age, alive):
    """balance: saldo real (trayectoria, año).
    alive: edad -> probabilidad de estar vivo hasta esa edad."""
    ages = start_age + np.arange(balance.shape[1])
    hit = (balance <= 0)
    dep_age = np.where(hit.any(1), ages[hit.argmax(1)], np.inf)  # D_i
    out = {f"agotamiento antes de los {a}": (dep_age <= a).mean()
           for a in (85, 90, 95)}                               # P_a
    out["agotamiento ponderado por supervivencia"] = np.mean(
        [alive.get(a, 0.0) if np.isfinite(a) else 0.0           # S(D_i)
         for a in dep_age])
    return out

def shortfall_rate(withdrawal, floor=0.75):
    """Proporción de trayectorias con algún año de retiro real menor que floor veces el del primer año."""
    return (withdrawal < floor * withdrawal[:, [0]]).any(1).mean()

def verdict_counts(verdicts, base_prob, lo=0.05, hi=0.95):
    """verdicts: dictamen por casilla. base_prob: probabilidad de fracaso de referencia, casilla x muestra."""
    ok = base_prob.apply(lambda r: r.between(lo, hi).all(), axis=1)
    return {"todas las casillas": verdicts.value_counts(normalize=True),
            "casillas distinguibles": verdicts[ok].value_counts(normalize=True)}
