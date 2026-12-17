# Capítulo 15 Trampa 3: costos, rotación y regímenes — code 2
import numpy as np

def cost_series(turn, vol, base_bp=10.0, mode="flat"):
    """Costo diario (en decimales). turn: rotación, vol: volatilidad diaria estimada."""
    c = base_bp / 10_000
    if mode == "vol":
        ref = np.nanmedian(vol)
        return turn * c * np.clip(vol / ref, 1.0, 5.0)
    return turn * c
