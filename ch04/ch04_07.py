# 4장 한국 시장 데이터의 빈틈 — 코드 7
import numpy as np

def episodes(flag, gap=21):
    """사건 표시(0/1)를 gap일 이상 떨어진 덩어리 수로 센다."""
    idx = np.flatnonzero(flag)
    if idx.size == 0:
        return 0
    return 1 + int((np.diff(idx) > gap).sum())
