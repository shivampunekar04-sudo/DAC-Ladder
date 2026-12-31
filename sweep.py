from mismatch import draw
from transfer import curve, errors


def study(n, pct, trials=200):
    worst = []
    for seed in range(trials):
        _, d = errors(curve(draw(n,pct,seed)))
        worst.append(min(d))
    return sum(x < -1 for x in worst), min(worst), worst.index(min(worst))


if __name__ == '__main__':
    print('bits,tolerance_pct,reversals_in_200,min_dnl,worst_seed')
    for n in (6,8,10):
        for pct in (.1,.5,1,2):
            count, low, seed = study(n,pct)
            print(f'{n},{pct},{count},{low:.6f},{seed}')
