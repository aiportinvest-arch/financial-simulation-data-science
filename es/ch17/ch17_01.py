# Capítulo 17 El nombre de una métrica cambia el resultado — code 1
import numpy as np

def shortfall_variants(real_w, floor=0.75, run=3):
    """real_w: retiros reales (trayectoria, año)."""
    line = floor * real_w[:, [0]]
    below = real_w < line
    streak = np.zeros(len(real_w), dtype=int)
    longest = streak.copy()
    for t in range(real_w.shape[1]):
        streak = np.where(below[:, t], streak + 1, 0)
        longest = np.maximum(longest, streak)
    depth = np.clip(line - real_w, 0, None).sum(1)
    return {"en algún año": below.any(1).mean(),
            f"{run} años seguidos": (longest >= run).mean(),
            "faltante promedio": depth.mean()}
