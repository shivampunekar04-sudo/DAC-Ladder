"""Map ideal targets to the closest measured voltage, even for folded curves."""
from bisect import bisect_left


def table(y,ref=3.3):
    pairs = sorted((v,k) for k,v in enumerate(y))
    out = []
    for i in range(len(y)):
        target = ref*i/len(y)
        j = bisect_left(pairs,(target,-1))
        candidates = pairs[max(0,j-1):j+1]
        out.append(min(candidates,key=lambda pair:abs(pair[0]-target))[1])
    return out


if __name__ == '__main__':
    from transfer import curve
    from mismatch import draw
    y = curve(draw(8,1,107))
    for codes in (range(256),table(y)):
        print(len(set(codes)),max(abs(y[k]-3.3*i/256) for i,k in enumerate(codes)))
