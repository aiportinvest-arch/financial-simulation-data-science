# Chapter 4 Gaps in Korean Market Data — code 4
import numpy as np

def neff(w):
    w = np.asarray(w, float)
    w = w / w.sum()          # re-divide if the sum is not 1
    return 1 / np.sum(w ** 2)

print(round(neff([0.4, 0.3, 0.2, 0.1]), 2))   # 3.33
print(round(neff([1, 1, 1, 1]), 2))           # 4.0
