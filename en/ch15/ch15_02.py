# Chapter 15 Trap 3: Costs, Turnover, Regimes — code 2
import numpy as np

def cost_series(turn, vol, base_bp=10.0, mode="flat"):
    """Daily cost (as a decimal). turn: turnover, vol: daily volatility estimate."""
    c = base_bp / 10_000
    if mode == "vol":
        ref = np.nanmedian(vol)
        return turn * c * np.clip(vol / ref, 1.0, 5.0)
    return turn * c
