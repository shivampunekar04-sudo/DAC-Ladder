from ladder import solve


def curve(parts, **options):
    """Use superposition so each resistor set needs only n solves."""
    n = len(parts)//2
    weights = [solve(parts,1<<i,**options) for i in range(n)]
    out = [0.]
    for w in weights:
        out += [x+w for x in out]
    return out


def errors(y):
    unit = (y[-1]-y[0])/(len(y)-1)
    if unit<=0:
        raise ValueError("Positive endpoint span required")
    return ([(a-y[0])/unit-i for i,a in enumerate(y)],
            [(b-a)/unit-1 for a,b in zip(y,y[1:])])
