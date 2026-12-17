# Capítulo 16 Escribir «no demostrado» como conclusión — code 5
from dataclasses import dataclass

@dataclass
class Result:
    cagr: float
    mdd: float   # negativo, p. ej. -30.1
    ce: float

def compare(current: dict, candidate: dict,
            tol_ce=0.2, tol_mdd=1.0) -> dict:
    """current, candidate: {nombre del escenario: Result}.
    tol_*: las diferencias menores se consideran 'iguales' (valores de ejemplo)."""
    wins, losses, ties = [], [], []
    for name, cur in current.items():
        new = candidate[name]
        d_ce = new.ce - cur.ce
        d_mdd = new.mdd - cur.mdd      # positivo: la caída es menos profunda
        if d_ce > tol_ce and d_mdd > -tol_mdd:
            wins.append(name)
        elif d_ce < -tol_ce or d_mdd < -tol_mdd:
            losses.append(name)
        else:
            ties.append(name)
    if wins and not losses:
        verdict = "evaluar adopción"
    elif losses:
        verdict = "mantener (mejora no demostrada)"
    else:
        verdict = "mantener (sin diferencia, requiere más pruebas)"
    return {"verdict": verdict, "wins": wins,
            "losses": losses, "ties": ties}
