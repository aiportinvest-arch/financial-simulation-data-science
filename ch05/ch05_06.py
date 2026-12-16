# 5장 시간을 맞추는 일 — 코드 6
import numpy as np

rng = np.random.default_rng(42)
n = 500
us = rng.normal(0, 1, n)
eps = rng.normal(0, 1, n)
kr = np.empty(n)
kr[0] = eps[0]
kr[1:] = 0.5 * us[:-1] + eps[1:]

print(np.corrcoef(us, kr)[0, 1])            # 같은 날짜: 0.035
print(np.corrcoef(us[:-1], kr[1:])[0, 1])   # 다음 거래일: 0.417
