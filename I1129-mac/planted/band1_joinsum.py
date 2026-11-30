"""#1129 measurement 2, what the loss means at the join: A_1(t_J) = sum_j b_j t_J^j at a = 1, z_J = 1/2 (t_J = 1/3),
from a reference band-1 run and from a lower-precision run. Prints per field the largest term max_j |b_j t_J^j|, the sum
|A_1(t_J)| (max over theta), the sum's error in the run, and the orders that dominate that error.
Usage: band1_joinsum.py RUN REF [--tJ=1/3] [--plant=J:REL]
Control: --plant=J:REL multiplies every field's order J of RUN by 1 + REL. With RUN = REF the reported error must be
REL times order J's largest term |b_J t_J^J| and must sit at j J.
--round=B rounds every value of RUN to B bits (midpoint) before the exact sum: with RUN = REF it gives the join error
of the coefficients' own rounding, with no recurrence."""
import sys
sys.path.insert(0, ".")
from band1_rec import load_run, dec, lg, OUTF, opt
from flint import ctx, arb

run, ref = [x for x in sys.argv[1:] if not x.startswith("--")]
m1, b1, _, _ = load_run(run)
m0, b0, _, _ = load_run(ref)
num, den = opt("tJ", "1/3").split("/")
plant = opt("plant", "")
PJ, PREL = (int(plant.split(":")[0]), plant.split(":")[1]) if plant else (None, None)
RB = int(opt("round", "0"))
print(f"{run} against {ref}: B {m1['prec']}, t_J {num}/{den}, plant {plant or 'none'}, round {RB or 'none'}")
with ctx.workprec(4000):
    tJ = arb(int(num)) / int(den)
    for f in OUTF:
        J = min(len(b0[f]), len(b1[f]))
        th = len(b0[f][0])
        s0 = [arb(0)] * th
        s1 = [arb(0)] * th
        tmax, jmax = -1e9, -1
        emax = []
        p = arb(1)
        for j in range(J):
            x0 = [dec(s) for s in b0[f][j]]
            x1 = [dec(s) for s in b1[f][j]]
            if RB:
                with ctx.workprec(RB):
                    x1 = [(+y).mid() for y in x1]
            if j == PJ:
                x1 = [y * (1 + arb(PREL)) for y in x1]
            tm = max(lg(y * p) for y in x0)
            if tm > tmax:
                tmax, jmax = tm, j
            emax.append(max(lg((u - v) * p) for u, v in zip(x1, x0)))
            s0 = [a + y * p for a, y in zip(s0, x0)]
            s1 = [a + y * p for a, y in zip(s1, x1)]
            p = p * tJ
        S = max(lg(y) for y in s0)
        E = max(lg(u - v) for u, v in zip(s1, s0))
        top = sorted(range(J), key=lambda j: -emax[j])[:3]
        print(f"  {f}: J {J}; largest term 1e{tmax:.1f} at j {jmax}; |A_1(t_J)| 1e{S:.1f}; "
              f"cancellation {tmax - S:.1f} decades; run's error 1e{E:.1f} (rel {E - S:.1f}); "
              f"largest error terms at j {top} (1e{emax[top[0]]:.1f})")
