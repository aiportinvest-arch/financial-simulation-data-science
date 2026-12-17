# Capítulo 13 Trampa 1: sobreajuste — code 4
def vector_auc(y, Z):
    """Calcula de una vez el AUC de cada columna de Z."""
    y = np.asarray(y) == 1
    n1 = y.sum()
    n0 = len(y) - n1
    ranks = rankdata(Z, axis=0)
    r1 = ranks[y].sum(axis=0)
    return (r1 - n1 * (n1 + 1) / 2) / (n1 * n0)
