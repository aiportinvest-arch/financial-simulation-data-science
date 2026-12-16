# 15장 함정 3 비용·회전·국면 — 코드 2
import numpy as np

def cost_series(turn, vol, base_bp=10.0, mode="flat"):
    """일별 비용(소수). turn: 회전, vol: 일별 변동성 추정치."""
    c = base_bp / 10_000
    if mode == "vol":
        ref = np.nanmedian(vol)
        return turn * c * np.clip(vol / ref, 1.0, 5.0)
    return turn * c
