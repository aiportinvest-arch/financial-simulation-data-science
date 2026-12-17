# Capítulo 4 Vacíos en los datos del mercado coreano — code 3
import numpy as np

def tracking(proxy_ret, index_ret, window=60):
    """Diferencia diaria, diferencia acumulada y error de seguimiento anualizado de los últimos window días."""
    p, i = np.asarray(proxy_ret), np.asarray(index_ret)
    d = p - i
    cum = np.prod(1 + p) - np.prod(1 + i)
    te = d[-window:].std(ddof=1) * np.sqrt(252)
    return d, cum, te
