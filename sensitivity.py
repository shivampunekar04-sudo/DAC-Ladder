"""Return the change in midscale step when replacing one part."""
from transfer import curve
from ladder import ideal
from mismatch import draw


def step(parts):
    y = curve(parts)
    i = len(y)//2
    return 1000*(y[i]-y[i-1])


def replacements(parts):
    for i,r in enumerate(ideal(len(parts)//2)):
        copy = parts.copy()
        copy[i] = r
        yield i,step(copy)-step(parts)


if __name__ == '__main__':
    parts = draw(8,1,107)
    print('index,ohms,step_change_mV')
    for i,d in sorted(replacements(parts),key=lambda x:-abs(x[1])):
        print(f'{i},{parts[i]:.3f},{d:.6f}')
