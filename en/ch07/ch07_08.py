# Chapter 7 Human or Bot? — code 8
import random

def sample_both_sides(kept, dropped, n=20, seed=0):
    """Draw the same number from the kept and dropped sides for a person to read."""
    rng = random.Random(seed)
    pick = lambda xs: rng.sample(sorted(xs), min(n, len(xs)))
    return pick(kept), pick(dropped)
