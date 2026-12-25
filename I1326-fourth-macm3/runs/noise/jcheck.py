"""jcheck.py STATE.npz M : the solver's Jacobian columns against central differences of the quad residual.
Per column: max |FD - J| over max |FD|. --mutate=hi drops the Jacobian's low part, which must raise the errors."""
import sys, time
sys.path[:0] = ["/Users/nathan/Source/choptuik-1328s4/hp", "/Users/nathan/Source/choptuik-1328s4/solver/proof"]
import mpmath as mp
import numpy as np
from multidouble import qd_axpy
from form_s import resample_s
from ladder_reduce import move
from ladder_solve import C, setup
from octo_corrector import load_o

path, M = sys.argv[1], int(sys.argv[2])
mutate = "--mutate=hi" in sys.argv
mp.mp.dps = 60
z8, meta = load_o(path)
if M != int(meta["M"]):
    z8, meta = resample_s(z8, int(meta["M"]), M, len(meta["nodes"])), dict(meta, M=M)
meta = dict(meta, kc=330)
z = [C(np.array(q)) for q in z8[:4]]
c = setup(meta, meta["D_str"], 13, 500, 5, z[0])
K, L = c.K, c.L
t = time.time()
J = c.J(z)
print(f"M {M}: L {L}, nodes {c.nodes}, Jacobian {time.time() - t:.0f} s", flush=True)
o = np.zeros(L)
pts = (0, M // 2 + 1, M - 1)
cols = [("p1", j) for j in pts] + [("c0", M + j) for j in pts]
for i in range(K):
    for f, nm in enumerate("pmc"):
        cols += [(f"node {i} {nm}", 2 * M + 3 * M * i + f * M + j) for j in (0, M // 2 + 1)]
cols += [("mh", 2 * M + 3 * M * K + j) for j in pts] + [("Delta", L - 1)]
worst = {}
for nm, j in cols:
    v = np.zeros(L)
    v[j] = 1.0
    h = 2.0 ** -90
    d = qd_axpy(-1.0, *c.F(move(z, -h * v, o)), *c.F(move(z, h * v, o)))
    s = 0.5 / h
    fd = [np.asarray(q) * s for q in d]
    Jj = [J[0][:, j], J[1][:, j] * (0.0 if mutate else 1.0), o, o]
    e = np.abs(np.asarray(qd_axpy(-1.0, *[C(np.asarray(q)) for q in Jj], *[C(q) for q in fd])[0]))
    i = int(e.argmax())
    r = e[i] / np.abs(fd[0]).max()
    worst[nm] = max(worst.get(nm, (0, 0, 0)), (r, j, i))
for nm, (r, j, i) in worst.items():
    print(f"  {nm:12s} rel error {r:.1e} (column {j}, row {i}, block {i // (3 * M) if i < 3 * M * K else 'horizon'})", flush=True)
