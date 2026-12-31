"""Independent KCL solution via Gaussian elimination."""
def voltage(p, k, load=None):
    n = len(p)//2
    a = [[0.]*(n+1) for _ in range(n)]
    for i in range(n):
        a[i][i] = 1/p[i]
        a[i][-1] = 3.3*((k>>i)&1)/p[i]
        if i:
            g = 1/p[n+i-1]
            a[i-1][i-1] += g
            a[i][i] += g
            a[i][i-1] = a[i-1][i] = -g
    a[0][0] += 1/p[-1]
    if load:
        a[-1][-2] += 1/load
    for i in range(n-1):
        f = a[i+1][i]/a[i][i]
        for j in range(i,n+1):
            a[i+1][j] -= f*a[i][j]
    return a[-1][-1]/a[-1][-2]
