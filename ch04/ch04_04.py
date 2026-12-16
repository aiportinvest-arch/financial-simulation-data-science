# 4장 한국 시장 데이터의 빈틈 — 코드 4
import numpy as np

def neff(w):
    w = np.asarray(w, float)
    w = w / w.sum()          # 합이 1이 아니면 다시 나눈다
    return 1 / np.sum(w ** 2)

print(round(neff([0.4, 0.3, 0.2, 0.1]), 2))   # 3.33
print(round(neff([1, 1, 1, 1]), 2))           # 4.0
