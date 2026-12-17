# Capítulo 15 Trampa 3: costos, rotación y regímenes — code 7
def tranche_weights(signal, base, low, n=4, period=21):
    """Divide el fondo en n partes y decide en días repartidos de forma pareja dentro de period."""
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
