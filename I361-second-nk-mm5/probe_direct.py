"""probe_direct.py W CENTRE JSON KEEP [--mutate=tabs|pbound|prow]: second_361_run's --probe=8 of the full block again, from the kept A, Al
and v, without forming the block, by nk_second's Probe; A u in float64"""
import json, sys, time
W, centre, record, keep = sys.argv[1:5]; mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), None)
assert mutate in (None, "tabs", "pbound", "prow")
sys.path.insert(0, W)
import numpy as np
from scipy.signal import fftconvolve
import nk_second as ns

run = json.load(open(record)); d = json.load(open(centre)); ns.RHO = tuple(d["rho"]); cen = ns.load_centre(centre)
S = ns.S; t0 = time.time()
b = object.__new__(ns.Bounds)
b.ko, b.kf, b.kappa = 4.0, 16.0, 5.0; b.cen, b.Jw, b.Mw, b.mut = cen, run["Jw"], run["Mw"], None
b.JB, b.MB, b.NB = run["blk"]; b.rho = cen.rho_num / cen.rho_den; b.e = cen.exact(0.25)
b.cA = np.abs(np.array(cen.ci[0], float) + 1j * np.array(cen.ci[1], float)) * 2.0 ** -S * ns.INF
b.YA = np.abs(np.array(cen.Yi[0], float) + 1j * np.array(cen.Yi[1], float)) * 2.0 ** -S * ns.INF
b.ZA, b.PA, b.Y2A = ns.upper(b.e["Z"]), ns.upper(b.e["P1"]), ns.upper(b.e["Y2"]); b.w = cen.wi * 2.0 ** -S
Yf, cf, wf = cen.floats(); b.B = B = ns.Block(ns.Float(b.rho, wf), Yf, cf, b.JB, b.MB, b.NB, b.kappa); b.d = B.weights()
b.n, b.nY, b.nC = B.n, B.nY, B.nC
z = np.load(keep + "/block.npz"); b.v = z["v"][z["of"]]
A, Al = (np.load(f"{keep}/{f}.npy", mmap_mode="r") for f in ("A", "Al")); C = ns.Coords(B); assert (C.of == z["of"]).all()
class Float64A(ns.RealInverse):
    """A u in float64: its error, at most gamma_n |A| |u| with |A| the column sums in v, is near 1e-12 of the bound v |u|
    that it is compared with"""

    def __matmul__(s, x):
        C = s.C; ip, im, i1 = C.ip, C.im, C.i1; u = np.zeros(C.n, complex); out = np.zeros(C.n, complex)
        u[C.A_of[i1]] = x[i1]; u[C.A_of[ip]] = (x[ip] + x[im]) / 2; u[C.B_of[ip]] = (x[ip] - x[im]) / 2j
        U2 = np.stack([u.real, u.imag], 1); Y2 = s.Ar @ U2 + s.Al @ U2; y = Y2[:, 0] + 1j * Y2[:, 1]
        out[i1] = y[C.A_of[i1]]
        out[ip] = y[C.A_of[ip]] + 1j * y[C.B_of[ip]]; out[im] = y[C.A_of[ip]] - 1j * y[C.B_of[ip]]
        return out


Al = np.asarray(Al); b.Aw = Float64A(np.asarray(A), Al, C); b.Aw.Al = Al; b.dd = True
Gw = ns.upper(b.e["Gw"]); mg = ns.hw(Gw); jj = np.arange(Gw.shape[0])[:, None]; mm = np.arange(-mg, mg + 1)[None, :]
tailw = Gw[~((jj <= b.JB) & (abs(mm) <= b.MB))].sum() * ns.INF
G = ns.mids(b.e["Gw"]); b.domega = -np.array([G[j, mg + m] if j < G.shape[0] and abs(m) <= mg else 0 for j, m in zip(B.yj, B.ym)])
wY, wC, _ = b.window(False)
if mutate == "tabs": wY, wC = wY * 0.5, wC * 0.5
jw = np.arange(b.Jw + 1)[:, None]; mw = np.arange(-b.Mw, b.Mw + 1)[None, :]
wYm = np.where((mw % 2 == 1) & ~((jw <= b.JB) & (abs(mw) <= b.MB)), wY, 0)
wCm = np.where((mw % 2 == 0) & ~((jw <= b.JB) & (abs(mw) <= b.NB)), wC, 0)
if mutate != "tabs":
    assert wYm.max() == run["Z"]["win_Y"] and wCm.max() == run["Z"]["win_c"], (wYm.max(), wCm.max())
out = dict(wY=wY, wC=wC, tot=np.zeros(b.n), tailw=tailw, block_arg=b.n - 1, **{k: run["Z"][k] for k in ("farj_Y", "farj_c", "farm_Y", "farm_c")},
           win_Y_arg=np.unravel_index(wYm.argmax(), wY.shape), win_c_arg=np.unravel_index(wCm.argmax(), wC.shape))
print(f"state rebuilt, mutate {mutate}: window table maxima {wYm.max():.6f} {wCm.max():.6f} ({time.time() - t0:.0f} s)", flush=True)
CASES = [("Y", 52, 807), ("Y", 21, -709)]


def pieces(P, label):
    for kind, j0, mu0 in CASES:
        dY, dc = P.dG(kind, j0, mu0)
        rows = np.array([ns.at(dY, j, m) for j, m in zip(B.yj, B.ym)] + [ns.at(dc, j, m) for j, m in zip(B.cj, B.cm)])
        m = P.measure(kind, j0, mu0); bd = out["wY"][j0, b.Mw + mu0]
        print(f"  {label:6s} {kind} j0={j0} mu0={mu0}: block rows of DG e: largest {np.abs(rows).max():.3e}, {int((rows != 0).sum())} nonzero; "
              f"measured {m:.10f}  bound {bd:.10f}  measured/bound {m / bd:.6f}", flush=True)


b.mut = mutate
t1 = time.time(); P = ns.Probe(b); assert P.conv is ns.conv_direct
pieces(P, "direct")
good, worst, kinds = P.run(out, 8)
print(f"direct: probe {'passes' if good else 'FAILS'}, largest measured/bound {worst:.6f} ({time.time() - t1:.0f} s)", flush=True)
raise SystemExit(0 if good else 1)
