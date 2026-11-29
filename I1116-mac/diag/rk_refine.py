import sys, numpy as np
ARGS = sys.argv[1:]; sys.path.insert(0, "/Users/nathan/Source/choptuik-i1116/solver/matter"); sys.argv = ["x"]
import ell_coll as ec
I = "/Users/nathan/Source/i1116-work/in/"
S, z, info = ec.load_state(I + "l1kc55k035m.jsonl", I + "sol_l1kc55k035m_D16.0000.npy", 16.0)
xs = np.array([1 - u for u in (0.10, 0.14, 0.18, 0.22)])
V = {}
for rf in (2, 4, 16):
    with np.errstate(all="ignore"):
        V[rf], tay, _ = ec.bg_from_state(S, z, xs, 110, refine=rf)
for j, u in enumerate((0.10, 0.14, 0.18, 0.22)):
    ser = np.array([sum(tay[i, k] * u ** k for k in range(111)) for i in range(5)])
    print(f"u {u}: |RK(4) - RK(16)| {np.max(np.abs(V[4][:, j] - V[16][:, j])):.1e}, |RK(2) - RK(16)| {np.max(np.abs(V[2][:, j] - V[16][:, j])):.1e}; "
          f"|u-series(110) - RK(16)| {np.max(np.abs(ser - V[16][:, j])):.1e}", flush=True)
