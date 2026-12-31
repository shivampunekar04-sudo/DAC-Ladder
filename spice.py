"""Write an optional SPICE operating-point deck for a single input."""
from mismatch import draw


def deck(p,k):
    n = len(p)//2
    yield f'R-2R code {k}, output n{n-1}'
    yield 'Vref ref 0 3.3'
    for i in range(n):
        rail = 'ref' if k & (1<<i) else '0'
        yield f'Rb{i} n{i} {rail} {p[i]}'
        if i<n-1:
            yield f'Rs{i} n{i} n{i+1} {p[n+i]}'
    yield f'Rt n0 0 {p[-1]}'
    yield '.op'
    yield '.end'


if __name__ == '__main__':
    print(*deck(draw(8,1,107),128),sep='\n')
