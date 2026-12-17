# Capítulo 15 Trampa 3: costos, rotación y regímenes — code 5
def exposure_split(w, ret, stats):
    """Mide lado a lado la estrategia y una estrategia constante con la misma ponderación promedio."""
    held = np.r_[w[0], w[:-1]]
    strat = held * ret
    const = np.full(len(ret), held.mean()) * ret
    return {"ponderación promedio": held.mean(),
            "estrategia": stats(strat), "constante": stats(const)}
