# Chapter 15 Trap 3: Costs, Turnover, Regimes — code 5
def exposure_split(w, ret, stats):
    """Measure the strategy alongside a constant strategy with the same average weight."""
    held = np.r_[w[0], w[:-1]]
    strat = held * ret
    const = np.full(len(ret), held.mean()) * ret
    return {"average weight": held.mean(),
            "strategy": stats(strat), "constant": stats(const)}
