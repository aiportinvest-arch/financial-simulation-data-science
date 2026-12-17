# 17장 지표의 이름이 결과를 바꾼다 — 코드 1
import numpy as np

def shortfall_variants(real_w, floor=0.75, run=3):
    """real_w: (경로, 연차) 실질 인출액."""
    line = floor * real_w[:, [0]]
    below = real_w < line
    streak = np.zeros(len(real_w), dtype=int)
    longest = streak.copy()
    for t in range(real_w.shape[1]):
        streak = np.where(below[:, t], streak + 1, 0)
        longest = np.maximum(longest, streak)
    depth = np.clip(line - real_w, 0, None).sum(1)
    return {"한 해라도": below.any(1).mean(),
            f"{run}년 연속": (longest >= run).mean(),
            "평균 부족분": depth.mean()}
