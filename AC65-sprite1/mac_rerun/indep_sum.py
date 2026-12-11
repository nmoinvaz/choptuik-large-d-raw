"""Review check: the partial sums of the stored lambda_k against the winding code's lambda*(d) (nlw_lambda_star.csv), with
a geometric tail estimate from the last ratio. Shares with the hierarchy only the CSV it reads."""
import csv, sys, mpmath as mp
mp.mp.dps = 60
lam = {int(r['k']): mp.mpf(r[[c for c in r if c.startswith('lam')][0]]) for r in csv.DictReader(open(sys.argv[1]))}
ref = {int(r['d']): mp.mpf(r['lambda_star']) for r in csv.DictReader(open(sys.argv[2]))}
K = max(lam); q = lam[K] / lam[K - 1]
for d in sorted(ref):
    s = sum(lam[k] / mp.mpf(d)**k for k in range(K + 1))
    last = lam[K] / mp.mpf(d)**K
    tail = last * (q / d) / (1 - q / d) if q < d else mp.inf
    print(f'd {d:4d}: S_{K} - stored {mp.nstr(s - ref[d], 3):>10s}   last term {mp.nstr(last, 3):>9s}   tail estimate {mp.nstr(tail, 3):>9s}   '
          f'(S + tail) - stored {mp.nstr(s + tail - ref[d], 3):>10s}')
