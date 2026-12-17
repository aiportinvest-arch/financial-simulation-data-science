# Capítulo 4 Vacíos en los datos del mercado coreano — code 7
import numpy as np

def episodes(flag, gap=21):
    """Cuenta las marcas de evento (0/1) como número de grupos separados por más de gap días."""
    idx = np.flatnonzero(flag)
    if idx.size == 0:
        return 0
    return 1 + int((np.diff(idx) > gap).sum())
