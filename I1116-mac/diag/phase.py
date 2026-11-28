# Phase of the top harmonic along the outgoing (m) and incoming (p) characteristics: k_c omega int dx / (x +- c_mean).
import sys, json, numpy as np
sys.path.insert(0, "/Users/nathan/Source/choptuik-i1116/solver/matter"); sys.path.insert(0, "/Users/nathan/Source/choptuik-i1116/solver")
from dss_ell import DSSEll, NODES_STD
rec, st, D = sys.argv[1], sys.argv[2], float(sys.argv[3])
r = [json.loads(l) for l in open(rec) if l.strip() and json.loads(l).get("D") == D][-1]
z = np.load(st)
S = DSSEll(kc=r["kc"], nodes=NODES_STD, n=D - 2, ell=1, Delta_ref=z[-1], Ks=r["Ks"], u0=r["u0"], rk=r.get("rk", 1))
f = S.fields(z); om = 2 * np.pi / f["Delta"]
xs = np.array([0.0] + list(NODES_STD) + [1.0])
cm = np.array([f["c0"].mean()] + [s[3].mean() for s in f["states"]] + [1.0])
cmin = np.array([f["c0"].min()] + [s[3].min() for s in f["states"]] + [1.0])
xf = np.linspace(0, 1, 2001); cf = np.interp(xf, xs, cm)
th_m = r["kc"] * om * np.trapezoid(1 / (xf + cf), xf)
g = lambda uL: r["kc"] * om * np.trapezoid(1 / (np.interp(np.linspace(0, 1 - uL, 2001), xs, cm) - np.linspace(0, 1 - uL, 2001)), np.linspace(0, 1 - uL, 2001))
print(f"D {D} k_c {r['kc']}: omega {om:.4f}, k_c omega {r['kc'] * om:.1f}; c(tau, 0) mean {cm[0]:.4f} min {cmin[0]:.4f}; "
      f"m-phase of the top harmonic over [0, 1] {th_m:.0f} rad ({th_m / 2 / np.pi:.0f} wavelengths); "
      f"p-phase over [0, 1 - uL] for uL 0.1, 0.05: {g(0.1):.0f}, {g(0.05):.0f} rad")
