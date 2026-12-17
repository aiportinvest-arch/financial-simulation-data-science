# Capítulo 13 Trampa 1: sobreajuste — code 7
def nested_walk_forward(n, fit_score, candidates, first=1200,
                        step=252, gap=63):
    """fit_score(c, train_idx, test_idx) -> (desempeño interno, puntaje de evaluación)"""
    picked, scores = [], []
    for start in range(first, n, step):
        tr_end = start - gap
        cut = int(tr_end * 0.7)
        inner_tr = np.arange(0, cut - gap)
        inner_va = np.arange(cut, tr_end)
        best = max(candidates,
                   key=lambda c: fit_score(c, inner_tr, inner_va)[0])
        test = np.arange(start, min(start + step, n))
        picked.append(best)
        scores.append(fit_score(best, np.arange(0, tr_end), test)[1])
    return picked, np.concatenate(scores)
