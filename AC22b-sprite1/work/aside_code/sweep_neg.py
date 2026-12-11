"""alpha_max(D) at real D (negative D in particular) by continuation in D, with the outward integration along the
polyline of sweep_path.py above (sign = +1) or below (sign = -1) the real pole of the outer profile.

Usage: sweep_neg.py prec out D1,D2,... [N [h [xmfac [sign [seed_jsonl]]]]]
D is given as a decimal string. Each D: planted alpha = 2 at z = 2D/(D-2) (|alpha - 2| is `planted_rel`), then the
stationary point of alpha over ln z, started from the previous D's (z, A, alpha) (the first D from the leading 1/D
terms, or from the last record of seed_jsonl). Appends one JSON line per D:
D, alpha_re, alpha_im, z, A, d2alpha/dlnz^2 (d2), the Newton Jacobian's determinant at the solution (jdet), planted_rel,
secs. The resonance D = -2j of the centre series (division by 2j + D) is refused: D must not be an even integer.
D < 0 amplifies round-off by (x_m/x_1)^|D| e^{x_m^2/2}: use prec >= 130 + 3.3 * (|D| log10(x_m/x_1) + x_m^2 / 4.6).
"""
import sys, json, time, math
import flint
from flint import arb, acb
import sp_bvp2 as B
import sweep_path as SP
from sweep_circle import alpha_of_z_c, alpha_max_c

if __name__ == '__main__':
    prec = int(sys.argv[1]); flint.ctx.prec = prec
    out = sys.argv[2]
    Ds = sys.argv[3].split(',')
    N = int(sys.argv[4]) if len(sys.argv) > 4 else 28
    h = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
    xmfac = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
    sign = int(sys.argv[7]) if len(sys.argv) > 7 else 1
    seed = sys.argv[8] if len(sys.argv) > 8 else None
    digits = prec*0.30103
    prev = None
    if seed:
        rec = [json.loads(l) for l in open(seed)][-1]
        prev = (acb(arb(rec['z_re']), arb(rec['z_im'])), None, acb(arb(rec['alpha_re']), arb(rec['alpha_im'])))
    for Ds in Ds:
        t0 = time.time()
        D = acb(arb(Ds))
        Dv = float(D.real.mid())
        if Dv < 0 and abs(Dv/2 - round(Dv/2)) < 1e-12:
            print('refusing D = %s: resonance of the centre series (D = -2j)' % Ds); continue
        zc = 2*D/(D - 2)
        P, X, xm = SP.make_problem(D, prec, N, h, xmfac, digits, sign, zc)
        tol = arb(2)**(-prec + 20)
        hh = arb(2)**(-prec//2)
        A0 = SP.planted_A(P, D, zc, prec)
        ap, Ap = alpha_of_z_c(P, zc, A0, acb(2), tol)
        rel = abs(ap - 2)
        if prev is None:
            z0 = 4 + (arb(41)/2 - 6*arb(2).log())/D; al0 = 2 + 1/(2*D) + arb(11)/(16*D*D)
        else:
            z0, _, al0 = prev
        A1 = P.A_guess(z0, al0)
        So1, _ = P.out(z0, al0)
        for _ in range(60):
            Si, _ = P.inn(A1, al0); Sj, _ = P.inn(A1 + hh, al0)
            dA = -(So1 - Si)/(-(Sj - Si)/hh)
            if abs(dA) > abs(A1)/5: dA = dA*abs(A1)/5/abs(dA)
            A1 = B.mid(A1 + dA)
            if abs(dA) < arb(2)**(-prec//2): break
        am, zs, As, d2 = alpha_max_c(P, z0, A1, al0, tol)
        prev = (zs, As, am)
        # determinant of the 2x2 Newton Jacobian dF/d(A, alpha) at the solution (zero where the matching folds)
        h2 = arb(2)**(-prec//3)
        f1, f2 = P.F(zs, As, am)
        a1, a2 = P.F(zs, As + h2, am)
        b1, b2 = P.F(zs, As, am + h2)
        jdet = ((a1 - f1)/h2)*((b2 - f2)/h2) - ((b1 - f1)/h2)*((a2 - f2)/h2)
        rec = dict(D=Ds, prec=prec, N=N, path_h=h, path_sign=sign, xmfac=xmfac, X='%.2f' % X, xm='%.4f' % xm,
                   alpha_re=am.real.str(60, radius=False), alpha_im=am.imag.str(10, radius=False),
                   z_re=zs.real.str(40, radius=False), z_im=zs.imag.str(10, radius=False),
                   A_re=As.real.str(25, radius=False), d2_re=d2.real.str(15, radius=False), d2_im=d2.imag.str(5, radius=False),
                   jdet_re=jdet.real.str(10, radius=False), jdet_im=jdet.imag.str(5, radius=False),
                   resid=(abs(f1) + abs(f2)).str(4, radius=False),
                   planted_rel=rel.str(4, radius=False), secs=round(time.time() - t0, 1))
        print(json.dumps(rec), flush=True)
        with open(out, 'a') as fh:
            fh.write(json.dumps(rec) + '\n')
