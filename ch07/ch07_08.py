# 7장 사람인가 봇인가 — 코드 8
import random

def sample_both_sides(kept, dropped, n=20, seed=0):
    """남긴 쪽과 뺀 쪽에서 같은 수를 뽑아 사람이 읽는다."""
    rng = random.Random(seed)
    pick = lambda xs: rng.sample(sorted(xs), min(n, len(xs)))
    return pick(kept), pick(dropped)
