# Chapter 4 Gaps in Korean Market Data — code 7
import numpy as np

def episodes(flag, gap=21):
    """Count event flags (0/1) as clusters separated by more than gap days."""
    idx = np.flatnonzero(flag)
    if idx.size == 0:
        return 0
    return 1 + int((np.diff(idx) > gap).sum())
