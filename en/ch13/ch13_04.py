# Chapter 13 Trap 1: Overfitting — code 4
def vector_auc(y, Z):
    """Compute AUC for every column of Z at once."""
    y = np.asarray(y) == 1
    n1 = y.sum()
    n0 = len(y) - n1
    ranks = rankdata(Z, axis=0)
    r1 = ranks[y].sum(axis=0)
    return (r1 - n1 * (n1 + 1) / 2) / (n1 * n0)
