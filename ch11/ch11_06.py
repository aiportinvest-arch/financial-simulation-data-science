# 11장 겹치는 라벨과 전진 검증 — 코드 6
import numpy as np
import pandas as pd

def purged_splits(index: pd.DatetimeIndex, n_folds: int,
                  horizon: int):
    """시간 순서대로 접기를 나누고,
    검증 시작 앞 horizon일을 훈련에서 뺀다."""
    pos = np.arange(len(index))
    folds = np.array_split(pos, n_folds)
    for k in range(1, n_folds):        # 첫 접기는 훈련으로만
        test = folds[k]
        lo = test[0]
        train = pos[pos < lo - horizon]  # 과거만, 끝에서 정화
        yield train, test

def thinned_auc(score, label, step: int, auc_fn):
    """step일 간격 표본의 AUC를 시작일마다 계산한다."""
    s, y = np.asarray(score), np.asarray(label)
    out = []
    for start in range(step):
        ss, yy = s[start::step], y[start::step]
        ok = ~np.isnan(yy)
        if yy[ok].min() != yy[ok].max():   # 두 부류가 다 있어야
            out.append(auc_fn(yy[ok], ss[ok]))
    return min(out), max(out)
