"""noise.py STATE.npz M : is form S's quad residual smooth in z? Second difference F(z+hv)+F(z-hv)-2F(z), per h.
A smooth residual gives h^2 times a constant; a low-precision part gives a level that does not fall with h.
--mutate=double rounds the residual to float64 first, and must show a level near 1e-17."""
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
mutate = "--mutate=double" in sys.argv
mp.mp.dps = 60
z8, meta = load_o(path)
if M != int(meta["M"]):
    z8, meta = resample_s(z8, int(meta["M"]), M, len(meta["nodes"])), dict(meta, M=M)
meta = dict(meta, kc=330)
z = [C(np.array(q)) for q in z8[:4]]
c = setup(meta, meta["D_str"], 13, 500, 5, z[0])
v = np.random.default_rng(1).standard_normal(c.L) * np.maximum(np.abs(z[0]), 1e-12)


def F(z):
    f = c.F(z)
    return [f[0], 0 * f[1], 0 * f[2], 0 * f[3]] if mutate else f


def diff(a, b, s):
    return qd_axpy(s, *b, *a)


o = np.zeros(c.L)
t = time.time()
f0 = F(z)
print(f"M {M}: |F| {np.abs(f0[0]).max():.2e}, one residual {time.time() - t:.1f} s, mutate {mutate}", flush=True)
for e in (90, 120, 150, 180):
    h = 2.0 ** -e
    fp, fm = F(move(z, h * v, o)), F(move(z, -h * v, o))
    d1 = [np.asarray(q) for q in diff(fp, fm, -1.0)]
    d2 = diff(diff(fp, f0, -1.0), diff(f0, fm, -1.0), -1.0)
    d2 = np.abs(np.asarray(d2[0]))
    i = int(d2.argmax())
    print(f"  h 2^-{e}: max |F(+)-F(-)|/2h {np.abs(d1[0]).max() / 2 / h:.3e}, max second difference {d2.max():.2e} at row {i} "
          f"(block {i // (3 * M) if i < 3 * M * c.K else 'horizon'}, field {(i % (3 * M)) // M}, point {i % M})", flush=True)
