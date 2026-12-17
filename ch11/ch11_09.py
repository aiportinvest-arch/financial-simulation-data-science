# 11장 겹치는 라벨과 전진 검증 — 코드 9
import numpy as np
import pandas as pd

idx = pd.bdate_range("2030-01-01", periods=600)   # 가상
h = 21
for train, test in purged_splits(idx, 6, h):
    assert train.max() + h < test.min()   # 라벨 창이 안 닿는다
    assert len(np.intersect1d(train, test)) == 0
    print(f"훈련 끝 {train.max()}, 검증 시작 {test.min()}, "
          f"버린 행 {test.min() - train.max() - 1}")
