# 13장 함정 1 과적합 — 코드 4
def vector_auc(y, Z):
    """Z의 각 열에 대한 AUC를 한 번에 계산한다."""
    y = np.asarray(y) == 1
    n1 = y.sum()
    n0 = len(y) - n1
    ranks = rankdata(Z, axis=0)
    r1 = ranks[y].sum(axis=0)
    return (r1 - n1 * (n1 + 1) / 2) / (n1 * n0)
