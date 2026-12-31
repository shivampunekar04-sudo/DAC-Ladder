import argparse
from mismatch import draw
from transfer import curve, errors

if __name__ == '__main__':
    cli = argparse.ArgumentParser(description="Export endpoint errors as CSV")
    cli.add_argument('--bits',type=int,choices=range(2,13),default=8)
    cli.add_argument('--pct',type=float,default=1)
    cli.add_argument('--seed',type=int,default=107)
    args = cli.parse_args()
    y = curve(draw(args.bits,args.pct,args.seed))
    a,b = errors(y)
    print('code,volts,inl_lsb,dnl_to_next_lsb')
    for k,v in enumerate(y):
        d = f'{b[k]:.7f}' if k<len(b) else ''
        print(f'{k},{v:.9f},{a[k]:.7f},{d}')
