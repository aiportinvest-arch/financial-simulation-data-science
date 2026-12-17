# Chapter 7 Human or Bot? — code 5
from collections import deque

def is_burst(times, window=10.0, k=8):
    """times: one key's screen request times (seconds), ascending."""
    q = deque()
    for t in times:
        q.append(t)
        while t - q[0] > window:
            q.popleft()
        if len(q) > k:
            return True
    return False
