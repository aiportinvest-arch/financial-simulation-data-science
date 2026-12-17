# Chapter 5 Getting the Timing Right — code 6
import numpy as np

rng = np.random.default_rng(42)
n = 500
us = rng.normal(0, 1, n)
eps = rng.normal(0, 1, n)
kr = np.empty(n)
kr[0] = eps[0]
kr[1:] = 0.5 * us[:-1] + eps[1:]

print(np.corrcoef(us, kr)[0, 1])            # same date: 0.035
print(np.corrcoef(us[:-1], kr[1:])[0, 1])   # next trading day: 0.417
