"""Issue #424: --centre 0 (the default) gives the residual of main (b88ef02a) bit for bit, in f64 and in arb (192 bits),
on #145's 32x101 root at D 50.007491 and on the same state with horizon rows K = 7. Exit 1 on any difference.
    python3 check_kc0_identical.py WORKTREE MAIN_COPY_DIR STATE.npz [--mutate=centre1]
--mutate=centre1 evaluates the new code with centre rows Kc = 1, so entries must differ and the check exit 1."""
import sys, importlib.util
import numpy as np


def load(name, path, extra):
    sys.path.insert(0, extra)
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    sys.path.pop(0)
    return m


wt, mainc, st = sys.argv[1:4]
KC = 1 if "--mutate=centre1" in sys.argv else 0
import flint
flint.ctx.prec = 192
newm = load("rt_model", f"{wt}/solver/rt/rt_model.py", f"{wt}/solver/rt")
newmp = load("rt_mp_new", f"{wt}/solver/rt/rt_mp.py", f"{wt}/solver/rt")
sys.modules.pop("rt_model")
oldm = load("rt_model", f"{mainc}/rt_model.py", mainc)
oldmp = load("rt_mp_old", f"{mainc}/rt_mp.py", mainc)
d = np.load(st)
z = d["zh"]
bad = 0
for K in (0, 7):
    a = newm.RT(float(d["D"]), int(d["Nt"]), int(d["N"]), horizon=K, centre=KC).residual(z)[0]
    b = oldm.RT(float(d["D"]), int(d["Nt"]), int(d["N"]), horizon=K).residual(z)[0]
    nd = int(np.sum(a != b))
    zo = np.array([flint.arb(float(h)) + flint.arb(float(l)) for h, l in zip(d["zh"], d["zl"])], dtype=object)
    am = newmp.RTmp(float(d["D"]), int(d["Nt"]), int(d["N"]), prec=192, horizon=K, centre=KC).residual_m(zo)
    bm = oldmp.RTmp(float(d["D"]), int(d["Nt"]), int(d["N"]), prec=192, horizon=K).residual_m(zo)
    ndm = sum(1 for x, y in zip(am, bm) if not (x.mid() == y.mid() and x.rad() == y.rad()))
    print(f"K = {K}, centre {KC}: f64 entries that differ from main: {nd} of {len(a)}; arb entries (midpoint or radius): "
          f"{ndm} of {len(am)}")
    bad += nd + ndm
print("exit", 1 if bad else 0)
sys.exit(1 if bad else 0)
