# 17장 지표의 이름이 결과를 바꾼다 — 코드 3
import numpy as np
import pandas as pd

try:
    depletion_metrics
except NameError:            # 이 파일만 따로 실행할 때
    from ch17_02 import depletion_metrics, shortfall_rate, verdict_counts

# 3절의 다섯 경로 (가상)
ages = np.arange(65, 111)
bal = np.ones((5, ages.size))
for i, d in enumerate([83, 88, 93, 99]):
    bal[i, ages >= d] = 0.0
alive = {83: 0.6, 88: 0.4, 93: 0.2, 99: 0.05}
for name, v in depletion_metrics(bal, 65, alive).items():
    print(f"{name}: {v:.0%}")

# 명목 고정 인출, 물가 연 3% (설명용 가정)
w = 1 / 1.03 ** np.arange(31)
print(shortfall_rate(np.tile(w[:9 + 1], (1, 1))),   # 0~9년
      shortfall_rate(np.tile(w[:10 + 1], (1, 1))))  # 0~10년

# 가상의 열 칸
v = pd.Series(["통과"] * 3 + ["구분 불가"] * 5 + ["나쁨"] * 2)
p = pd.DataFrame({"dev": [0.3] * 10, "all": [0.3] * 10})
p.loc[[3, 4, 5, 6], "dev"] = 0.02
for k, s in verdict_counts(v, p).items():
    print(k, s.round(2).to_dict())
