# Capítulo 9 El informe de verificación automática — code 7
import numpy as np

def psi(expected, actual, eps=1e-4):
    """expected, actual: proporciones por intervalo. Devuelve también la cantidad de intervalos vacíos."""
    e = np.asarray(expected, float)
    a = np.asarray(actual, float)
    empty = int((e == 0).sum() + (a == 0).sum())
    e, a = np.clip(e, eps, None), np.clip(a, eps, None)
    return float(((a - e) * np.log(a / e)).sum()), empty

print(psi([.25] * 4, [.10, .20, .30, .40]))   # (0.228..., 0)
