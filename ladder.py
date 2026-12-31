"""Thevenin reduction from LSB to output. All resistances in ohms."""
from math import isfinite


def solve(parts, code, ref=3.3, load=None):
    n = len(parts)//2
    if len(parts)!=2*n or not 2<=n<=12 or not 0<=code<2**n:
        raise ValueError("Check ladder size or code")
    if any(not isfinite(x) or x<=0 for x in [*parts, ref, *([] if load is None else [load])]):
        raise ValueError("Expected positive finite values")
    v, r = 0., parts[-1]
    for i in range(n):
        branch = parts[i]
        source = ref if code & (1<<i) else 0.
        v = (source*r + v*branch)/(r+branch)
        r = r*branch/(r+branch)
        if i<n-1:
            r += parts[n+i]
    return v if load is None else v*load/(load+r)


def ideal(n):
    return [20000.]*n + [10000.]*(n-1) + [20000.]
