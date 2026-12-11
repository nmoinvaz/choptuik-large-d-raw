"""Nearest singularity of alpha_max(u) from the Cauchy coefficients of series.py (series.csv), by the differential
approximants of sing.py, with the Domb-Sykes ratios and the Pade of f'/f of radius.py beside them.

Usage: analyze_series.py series.csv out.csv [Kmin:Kmax:step] [scale] [--tol=...]
The planted test of the same code (sing.py run_planted) is NOT run here; run `sing.py` first with the circles and
sigma of the series (the checks of CRITERIA.md A7 are made by run_all.sh, which refuses to continue when it fails).
Reads a_k (column 2) for k = 0..K, drops a_0 (0 by the series' constant), uses c_k = a_{k+1} (so c_0 = 1/2).
singularity.csv: K, s_re, s_im, exponent, spread_s, spread_e, support, napprox, with radius |s| and arg(s) of the
cluster. The spread is the 10-90 percentile range of the members, an estimator range and not an enclosure.
"""
import sys, csv
import mpmath as mp
import sing

mp.mp.dps = 90


def load(fn):
    rows = list(csv.reader(open(fn)))[1:]
    return [mp.mpf(r[1]) for r in rows], [mp.mpf(r[2]) for r in rows]


def ratios(c):
    return [c[k]/c[k - 1] for k in range(1, len(c))]


def main():
    fn, out = sys.argv[1], sys.argv[2]
    rng = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith('--') else '24:40:4'
    scale = float(sys.argv[4]) if len(sys.argv) > 4 and not sys.argv[4].startswith('--') else 0.1
    k0, k1, st = (int(t) for t in rng.split(':'))
    a, err = load(fn)
    c = a[1:]   # c_k = a_{k+1}
    print('coefficient ratios a_{k+1}/a_k (k = 1..): ' + ' '.join(mp.nstr(c[k]/c[k - 1], 4) for k in range(1, min(len(c), 30))))
    rows = []
    for K in range(k0, k1 + 1, st):
        res = sing.da_singularity(c[:K], scale, Lmax=int(opt('Lmax', 4)), depth=int(opt('depth', 2)))
        if res is None:
            print('K = %d: no cluster' % K)
            continue
        s = res['s']
        print('K = %2d  singularity %s  |s| = %s  arg = %s  exponent %s (+-%s, 10-90 pct)  s-spread %s  support %d/%d' % (
            K, mp.nstr(s, 7), mp.nstr(abs(s), 6), mp.nstr(mp.arg(s), 5), mp.nstr(mp.re(res['e']), 5),
            mp.nstr(res['spread_e'], 2), mp.nstr(res['spread_s'], 2), res['support'], res['napprox']), flush=True)
        rows.append((K, s, res))
    with open(out, 'w') as fh:
        fh.write('K,s_re,s_im,radius,arg,exponent,spread_exponent,spread_s,support,napprox\n')
        for K, s, res in rows:
            fh.write('%d,%s,%s,%s,%s,%s,%s,%s,%d,%d\n' % (K, mp.nstr(mp.re(s), 12), mp.nstr(mp.im(s), 12), mp.nstr(abs(s), 12),
                                                        mp.nstr(mp.arg(s), 8), mp.nstr(mp.re(res['e']), 8), mp.nstr(res['spread_e'], 3),
                                                        mp.nstr(res['spread_s'], 3), res['support'], res['napprox']))


def opt(name, d):
    return next((x.split('=', 1)[1] for x in sys.argv if x.startswith('--%s=' % name)), d)


if __name__ == '__main__':
    main()
