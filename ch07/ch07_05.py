# 7장 사람인가 봇인가 — 코드 5
from collections import deque

def is_burst(times, window=10.0, k=8):
    """times: 한 키의 화면 요청 시각(초), 오름차순."""
    q = deque()
    for t in times:
        q.append(t)
        while t - q[0] > window:
            q.popleft()
        if len(q) > k:
            return True
    return False
