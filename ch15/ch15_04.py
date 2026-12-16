# 15장 함정 3 비용·회전·국면 — 코드 4
import numpy as np

def whipsaws(w, k=10, eps=1e-9):
    """비중을 줄인 뒤 k거래일 안에 다시 늘린 횟수."""
    d = np.diff(np.asarray(w, dtype=float))
    n = 0
    for i in np.where(d < -eps)[0]:
        if (d[i + 1:i + 1 + k] > eps).any():
            n += 1
    return n
