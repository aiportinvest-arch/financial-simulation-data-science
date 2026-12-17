# Capítulo 7 ¿Persona o bot? — code 8
import random

def sample_both_sides(kept, dropped, n=20, seed=0):
    """Saca el mismo número del lado conservado y del lado descartado para que una persona los lea."""
    rng = random.Random(seed)
    pick = lambda xs: rng.sample(sorted(xs), min(n, len(xs)))
    return pick(kept), pick(dropped)
