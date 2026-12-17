# Capítulo 15 Trampa 3: costos, rotación y regímenes — code 4
import numpy as np

def whipsaws(w, k=10, eps=1e-9):
    """Número de veces en que, tras reducir la ponderación, se la volvió a subir dentro de k días hábiles."""
    d = np.diff(np.asarray(w, dtype=float))
    n = 0
    for i in np.where(d < -eps)[0]:
        if (d[i + 1:i + 1 + k] > eps).any():
            n += 1
    return n
