from random import Random
from ladder import ideal


def draw(n, percent, seed):
    if not 0<=percent<100:
        raise ValueError("Tolerance must be in [0,100)")
    rng = Random(seed)
    return [r*(1+rng.uniform(-percent,percent)/100) for r in ideal(n)]
