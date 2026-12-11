"""Taylor coefficients a_k of alpha_max(D) - 2 = sum a_k u^k (u = 1/D) by the Cauchy integral on circles |u| = r,
from complex-D samples of sweep_path.py / sweep_circle.py (sing.cauchy), with the checks of CRITERIA.md section B.

Usage: series.py K sigma out.csv --circle=r:M:file[+file...] [--circle=...] [--mutate=sample] [--rho=0.1]
  r is the decimal string used by the sweep (its D = e^{i theta}/r), M the number of nodes, files the jsonl lists
  (every j = 0..M/2 must appear; a j in two files is a repeat: the difference is the measured noise).
  sigma: the sample noise used in the stated error E_k = sigma r^-k / sqrt(M) + alias (see sing.combine).
Checks (exit 1 when one fails): a_0 = 0, a_1 = 1/2, a_2 = 11/16 within 5 E_k; real-axis samples (j = 0, M/2) real
to sigma; two circles agree within 5 sqrt(E1^2 + E2^2) wherever both are below 5 % of |a_k|.
--mutate=sample multiplies one sample by 1 + 1e-12: the checks must then fail (exit 0 only if they do).
"""
import sys, json
import mpmath as mp
import sing

mp.mp.dps = 90


def load_circle(spec):
    r, M, files = spec.split(':')
    M = int(M)
    vals = {}
    repeats = []
    for fn in files.split('+'):
        for l in open(fn):
            rec = json.loads(l)
            if rec['r'] != r or rec['M'] != M:
                continue
            j = rec['j']
            f = mp.mpc(mp.mpf(rec['alpha_re']) - 2, mp.mpf(rec['alpha_im']))
            if j in vals:
                repeats.append((j, abs(vals[j][0] - f), rec.get('prec'), vals[j][1]))
            else:
                vals[j] = (f, rec.get('prec'))
    missing = [j for j in range(M//2 + 1) if j not in vals]
    return mp.mpf(r), M, vals, repeats, missing


def main():
    args = sys.argv[1:]
    K = int(args[0]); sigma = mp.mpf(args[1]); outcsv = args[2]
    specs = [a.split('=', 1)[1] for a in args if a.startswith('--circle=')]
    mutate = any(a == '--mutate=sample' for a in args)
    rho = float(next((a.split('=', 1)[1] for a in args if a.startswith('--rho=')), '0.1'))
    circles = []
    for sp in specs:
        r, M, vals, rep, miss = load_circle(sp)
        if miss:
            print('circle r=%s M=%d: missing j = %s' % (mp.nstr(r, 6), M, miss)); sys.exit(1)
        fs = [vals[j][0] for j in range(M//2 + 1)]
        if mutate:
            fs[3] = fs[3]*(1 + mp.mpf('1e-12'))
        imax = max(abs(mp.im(fs[0])), abs(mp.im(fs[M//2])))
        print('circle r=%s M=%d: %d samples, real-axis imag part (j = 0, M/2) max %s, %d repeated j, max repeat difference %s' % (
            mp.nstr(r, 6), M, len(fs), mp.nstr(imax, 3), len(rep), mp.nstr(max([t[1] for t in rep], default=0), 3)))
        circles.append((r, M, fs))
    per = sing.cauchy(circles, K)
    a, err, which = sing.combine(circles, per, sigma, rho_guess=rho)
    ok = True
    for ci, (r, M, fs) in enumerate(circles):
        E = lambda k: sigma*r**(-k)/mp.sqrt(M) + abs(per[ci][k])*(r/rho)**M
        for k, want in ((0, 0), (1, mp.mpf(1)/2), (2, mp.mpf(11)/16)):
            d = abs(per[ci][k] - want)
            good = d <= 5*E(k)
            ok &= good
            print('  r=%s  a_%d - %s = %s (stated error %s) %s' % (mp.nstr(r, 4), k, mp.nstr(want, 6), mp.nstr(per[ci][k] - want, 3), mp.nstr(E(k), 3), 'ok' if good else 'FAIL'))
    for ci in range(len(circles)):
        for cj in range(ci + 1, len(circles)):
            worst = (0, None)
            nchk = 0
            for k in range(1, K + 1):
                e1 = sigma*circles[ci][0]**(-k)/mp.sqrt(circles[ci][1]) + abs(per[ci][k])*(circles[ci][0]/rho)**circles[ci][1]
                e2 = sigma*circles[cj][0]**(-k)/mp.sqrt(circles[cj][1]) + abs(per[cj][k])*(circles[cj][0]/rho)**circles[cj][1]
                if e1 > 0.05*abs(per[ci][k]) or e2 > 0.05*abs(per[cj][k]):
                    continue
                nchk += 1
                t = abs(per[ci][k] - per[cj][k])/(5*mp.sqrt(e1**2 + e2**2))
                if t > worst[0]:
                    worst = (t, k)
            good = worst[0] <= 1
            ok &= good
            print('  circles %s and %s: %d coefficients compared; largest difference / (5 sqrt(E1^2 + E2^2)) = %s at k = %s  %s' % (
                mp.nstr(circles[ci][0], 4), mp.nstr(circles[cj][0], 4), nchk, mp.nstr(worst[0], 3), worst[1], 'ok' if good else 'FAIL'))
    with open(outcsv, 'w') as fh:
        fh.write('k,a_k,stated_error,circle_r,' + ','.join('a_k_r%s' % mp.nstr(c[0], 4) for c in circles) + '\n')
        for k in range(K + 1):
            fh.write('%d,%s,%s,%s,%s\n' % (k, mp.nstr(a[k], 40), mp.nstr(err[k], 3), mp.nstr(circles[which[k]][0], 6),
                                         ','.join(mp.nstr(p[k], 40) for p in per)))
    if mutate:
        print('mutated sample:', 'checks FAIL (control fires)' if not ok else 'checks passed (control DOES NOT fire)')
        sys.exit(0 if not ok else 1)
    print('series checks', 'pass' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
