"""#1129 scratch: where the horizon series' band lives in its orders at D 1e3. At the converged factored state z
(A_0 at ks 160, a 1; Delta(z) - Delta_ref = +1e-10) the horizon block of residual_s (rows 3M..6M: p, m, c at x_l
against the node) is evaluated with the Moebius series stopped at order K, for each K in the list, at a = A, and at
z + dd e_Delta. Each row is the exact sum of its eight parts (mpmath, 3392 bits). Printed per K and field: the sum of
orders K_prev + 1..K at the join, max over the rows, of F and of (F(z + dd e_Delta) - F(z))/dd; the same for orders
161..K (everything past A_0's ks 160). With N = n/2 = 499, orders >= N belong to the band E^1 A_1 and above.
Reported, not judged.
Usage: probe_ks.py FACT.npz A K1,K2,... [dd] [threads]"""
import sys
import time
import numpy as np
import mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
import form_s
from factored_check import kernel_report
from octo_corrector import load_o, o8
from multidouble import od_axpy

print("kernel", kernel_report(), flush=True)
z8, mt = load_o(sys.argv[1])
a = float(sys.argv[2])
KS = [int(k) for k in sys.argv[3].split(",")]
dd = float(sys.argv[4]) if len(sys.argv) > 4 else 1e-20
th = int(sys.argv[5]) if len(sys.argv) > 5 else 1
M = int(mt["M"])
with mp.workdps(60):
    D = mp.mpf(mt["D_str"])
z = [np.ascontiguousarray(p) for p in o8(z8)]
L = len(z[0])
e = np.zeros(L)
e[-1] = dd
zd = [np.ascontiguousarray(p) for p in o8(od_axpy(1.0, *([e] + [np.zeros(L)] * 7), *z))]
ROWS = range(3 * M, 6 * M)
FIELDS = (("p", range(3 * M, 4 * M)), ("m", range(4 * M, 5 * M)), ("c", range(5 * M, 6 * M)))


def hrows(K, zz):
    s = form_s.make_solver_s(D, M, mt["nodes"], kt=int(mt.get("kt", 36)), kc=int(mt["kc"]), ks=K, threads=th,
                             kfreeze=mt["kfreeze"], segs=None, mob=a)
    s.set_two_pi(int(mt["two_pi"]))
    s.set_freeze_m(int(mt["freeze_m"]))
    F = [np.asarray(p) for p in s.residual_s([np.ascontiguousarray(p) for p in zz])]
    with mp.workprec(64 * 53):
        return {i: mp.fsum(mp.mpf(float(p[i])) for p in F) for i in ROWS}


def fmax(d, rows):
    return float(max(abs(d[i]) for i in rows))


print(f"D {mt['D_str']} M {M}: state {sys.argv[1]}; a {a}; dd {dd:g}; N = n/2 = {(float(mt['D_str']) - 2) / 2:g}",
      flush=True)
base = None
prev = None
with mp.workprec(64 * 53):
    for K in KS:
        t0 = time.time()
        F, Fd = hrows(K, z), hrows(K, zd)
        G = {i: (Fd[i] - F[i]) / dd for i in ROWS}
        if base is None:
            base = (F, G)
            prev = (F, G)
            print(f"K {K}: F max {fmax(F, ROWS):.3e}, dF/dDelta max {fmax(G, ROWS):.3e} ({time.time() - t0:.0f} s)",
                  flush=True)
            continue
        line = [f"K {K} ({time.time() - t0:.0f} s):"]
        for nm, rr in FIELDS:
            step = fmax({i: F[i] - prev[0][i] for i in rr}, rr)
            stepd = fmax({i: G[i] - prev[1][i] for i in rr}, rr)
            tot = fmax({i: F[i] - base[0][i] for i in rr}, rr)
            totd = fmax({i: G[i] - base[1][i] for i in rr}, rr)
            line.append(f"{nm}: orders>{KS[KS.index(K) - 1]} {step:.3e} d {stepd:.3e}; >{KS[0]} {tot:.3e} d {totd:.3e}")
        print("  ".join(line), flush=True)
        prev = (F, G)
print("utc", time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), flush=True)
