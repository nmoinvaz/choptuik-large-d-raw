"""Coefficients of alpha_max(u) - 2 = sum_{k>=1} a_k u^k (u = 1/D) by weighted least squares on the samples that exist
(real D = 4..500 from sweep_D.py, arcs of circles in complex D from sweep_path.py / sweep_circle.py, |theta| <= 90
deg), then the nearest singularity by the differential approximants of sing.py. Planted test on the same points.

A full Cauchy circle needs D with Re D < 0 (theta up to 180 deg), where the outward solution has strings of poles in the
complex x plane (notes in REPORT.md), so the coefficients come from a fit over the points that exist.

Points: (u, f = alpha_max - 2, sigma). Rows: real and imaginary parts, divided by sigma. Basis (u/s)^k, k = 1..K,
s = max |u|; a_0 = 0 is not fitted (alpha_max(D -> infinity) = 2). Stated error of a_k: sqrt of the diagonal of
(A^T A)^-1 with the rows' sigma (the noise's propagation, not the truncation error; the weighted rms residual of the fit
is printed beside it: a residual far above 1 is truncation or wrong sigma).

Usage:
  fitseries.py planted K spec... [--mutate=rho|arg] [--rho=0.1]
  fitseries.py real K out.csv spec...
spec (comma list in --real= / --arc= options):
  --real=file:sigma[:Dmin]     sweep_D.jsonl rows (D, alpha_max), D >= Dmin (default 5)
  --arc=file:sigma_factor      sweep_path.jsonl rows; sigma_j = sigma_factor * planted_rel_j, floor 1e-45
"""
import sys, json
import mpmath as mp
import sing

mp.mp.dps = 90


def load_points(reals, arcs):
    pts = []
    for fn, sg, Dmin in reals:
        for l in open(fn):
            r = json.loads(l)
            if mp.mpf(r['D']) >= Dmin:
                pts.append((1/mp.mpf(r['D']), mp.mpf(r['alpha_max']) - 2, sg, 'real:' + fn.split('/')[-2]))
    seen = set()
    for fn, fac in arcs:
        for l in open(fn):
            r = json.loads(l)
            key = (r['r'], r['M'], r['j'], r['prec'])
            if key in seen:
                continue
            seen.add(key)
            D = mp.mpc(mp.mpf(r['D_re']), mp.mpf(r['D_im']))
            sg = max(fac*mp.mpf(r['planted_rel']), mp.mpf('1e-45'))
            pts.append((1/D, mp.mpc(mp.mpf(r['alpha_re']) - 2, mp.mpf(r['alpha_im'])), sg, 'arc:' + r['r'][:6]))
    return pts


def design(pts, K):
    """Weighted real design matrix and the scale s."""
    s = max(abs(p[0]) for p in pts)
    rows, tags = [], []
    for p in pts:
        u, sg = p[0], p[2]
        w = [(u/s)**k for k in range(1, K + 1)]
        rows.append([mp.re(t)/sg for t in w]); tags.append((p, 're'))
        if mp.im(u) != 0:
            rows.append([mp.im(t)/sg for t in w]); tags.append((p, 'im'))
    return rows, tags, s


def fit(pts_f, K, rows=None, tags=None, s=None):
    """pts_f: list of (u, f, sigma, tag). Returns a_1..a_K, stated errors, weighted rms residual."""
    if rows is None:
        rows, tags, s = design(pts_f, K)
    byp = {id(p): p for p in pts_f}
    rhs = []
    for (p, part) in tags:
        f = p[1]
        rhs.append((mp.re(f) if part == 're' else mp.im(f))/p[2])
    A = mp.matrix(rows)
    b = mp.matrix(rhs)
    x, res = mp.qr_solve(A, b)
    # covariance (A^T A)^-1 by Cholesky-free inversion in high precision
    cov = (A.T*A)**-1
    a = [x[k]/s**(k + 1) for k in range(K)]
    e = [mp.sqrt(cov[k, k])/s**(k + 1) for k in range(K)]
    return a, e, res/mp.sqrt(len(rhs))


def planted_points(pts, case, mutate=None, seed=3):
    import random
    rnd = random.Random(seed)
    c = dict(case)
    if mutate == 'rho':
        c['s'] = case['s']*mp.mpf('1.3')
    elif mutate == 'arg':
        c['s'] = case['s']*mp.expj(0.3) if case['pair'] else case['s']*mp.mpf('1.3')
    out = []
    for i, p in enumerate(pts):
        u, sg = p[0], p[2]
        v = sing.planted_value(u, c)
        v = v + (mp.mpc(rnd.gauss(0, 1), rnd.gauss(0, 1))*sg/mp.sqrt(2) if mp.im(u) != 0 else rnd.gauss(0, 1)*sg)
        out.append((u, v, sg, p[3]))
    return out


def main():
    args = sys.argv[1:]
    mode = args[0]; K = int(args[1])
    opt = lambda n, d: next((x.split('=', 1)[1] for x in args if x.startswith('--%s=' % n)), d)
    reals = [(t.split(':')[0], mp.mpf(t.split(':')[1]), mp.mpf(t.split(':')[2]) if len(t.split(':')) > 2 else mp.mpf(5)) for t in opt('real', '').split(',') if t]
    arcs = [(t.split(':')[0], mp.mpf(t.split(':')[1])) for t in opt('arc', '').split(',') if t]
    pts = load_points(reals, arcs)
    nre = sum(1 for p in pts if mp.im(p[0]) == 0)
    print('%d points: %d real, %d complex (conjugates implied); sigma from %s to %s' % (
        len(pts), nre, len(pts) - nre, mp.nstr(min(p[2] for p in pts), 2), mp.nstr(max(p[2] for p in pts), 2)), flush=True)
    rows, tags, s = design(pts, K)
    Lmax, depth = int(opt('Lmax', '4')), int(opt('depth', '2'))
    kdas = [int(t) for t in opt('Kda', str(K)).split(',')]
    if mode == 'planted':
        mut = opt('mutate', None)
        npass = 0
        cases = sing.planted_cases()
        for case in cases:
            pp = planted_points(pts, case, mut)
            a, e, rms = fit(pp, K, rows, tags, s)
            res = sing.da_singularity([mp.mpf(1)/2*0 + t for t in a], 0.1, Lmax=Lmax, depth=depth)   # c_k = a_{k+1}
            ok, msg = sing.check_case(res, case, 0.01, 0.15)
            npass += ok
            print('  %-26s %s  %s  (a1-1/2 = %s, rms %s)' % (case['name'], 'ok  ' if ok else 'FAIL', msg, mp.nstr(a[0] - mp.mpf(1)/2, 2), mp.nstr(rms, 2)), flush=True)
        print('planted: %d of %d pass' % (npass, len(cases)))
        if mut:
            sys.exit(0 if npass == 0 else 1)
        sys.exit(0 if npass == len(cases) else 1)
    else:
        out = args[2]
        a, e, rms = fit(pts, K, rows, tags, s)
        print('fit K = %d: weighted rms residual %s; a_1 - 1/2 = %s (stated %s), a_2 - 11/16 = %s (stated %s)' % (
            K, mp.nstr(rms, 3), mp.nstr(a[0] - mp.mpf(1)/2, 3), mp.nstr(e[0], 2), mp.nstr(a[1] - mp.mpf(11)/16, 3), mp.nstr(e[1], 2)))
        with open(out, 'w') as fh:
            fh.write('k,a_k,stated_error\n0,0,0\n')
            for k in range(K):
                fh.write('%d,%s,%s\n' % (k + 1, mp.nstr(a[k], 40), mp.nstr(e[k], 3)))
        for k in range(K):
            print('  a_%-2d %s  +- %s' % (k + 1, mp.nstr(a[k], 20), mp.nstr(e[k], 2)))


if __name__ == '__main__':
    main()
