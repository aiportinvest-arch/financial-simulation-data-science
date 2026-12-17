# Chapter 15 Trap 3: Costs, Turnover, Regimes — code 7
def tranche_weights(signal, base, low, n=4, period=21):
    """Split the money into n sleeves and decide on days spread evenly across period."""
    target = np.where(np.asarray(signal) == 1, low, base)
    books = np.full(n, base, dtype=float)
    out = np.empty(len(target))
    offs = [round(i * period / n) for i in range(n)]
    for t in range(len(target)):
        for i, off in enumerate(offs):
            if t % period == off:
                books[i] = target[t]
        out[t] = books.mean()
    return out
