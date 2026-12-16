# 12장 백테스트 엔진 직접 짜기 — 코드 4
import numpy as np

def step_rule(p, hi=0.30, low_weight=0.4):
    """확률이 hi를 넘으면 비중을 낮춘다."""
    return np.where(p > hi, low_weight, 1.0)

def linear_rule(p, p0=0.10, p1=0.40, floor=0.4):
    """p0 이하는 1, p1 이상은 floor, 그 사이는 직선."""
    x = np.clip((p - p0) / (p1 - p0), 0, 1)
    return 1 - x * (1 - floor)
