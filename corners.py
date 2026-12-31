"""Enumerate discrete end-of-tolerance combinations for a small ladder."""
from itertools import product
from transfer import curve,errors
from ladder import ideal


def limits(bits,pct):
    if not 2<=bits<=6 or not 0<=pct<100:
        raise ValueError('Use 2..6 bits and 0..99 percent')
    for signs in product((-1,1), repeat=2*bits):
        p = [x*(1+s*pct/100) for x,s in zip(ideal(bits),signs)]
        yield min(errors(curve(p))[1])


if __name__ == '__main__':
    for pct in (1,2,5):
        result = list(limits(6,pct))
        print(pct,len(result),min(result),sum(x<-1 for x in result))
