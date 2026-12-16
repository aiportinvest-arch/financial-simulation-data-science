# 11장 겹치는 라벨과 전진 검증 — 코드 3
import numpy as np

def forward_folds(n, n_folds=6, gap=21):
    """훈련은 검증 시작보다 gap일 앞에서 끝난다."""
    folds = np.array_split(np.arange(n), n_folds)
    for test in folds[1:]:
        train = np.arange(0, test[0] - gap)
        yield train, test
