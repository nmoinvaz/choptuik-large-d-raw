"""Block 0 (centre series -> node 0) of a state's residual by harmonic: per field, the amplitudes in harmonic bands and the
five largest harmonics; also tail_c. p, m odd harmonics (antiperiodic on the half grid), a, c even.
    python -I block0_spectrum.py STATE.npz --hp=<hp dir> [--threads=4]"""
import os
import sys

import numpy as np

opt = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
sys.path.insert(0, os.path.abspath(opt["hp"]))
from hpkernel import driver as drv  # noqa: E402
import lowD_dd  # noqa: E402

for path in [a for a in sys.argv[1:] if not a.startswith("--")]:
    zh, zl, m = drv.load(path)
    M, nodes = int(m["M"]), list(m["nodes"])
    s = drv.make_solver(m["D"], M, nodes=nodes, kt=m["kt"], kc=int(m["kc"]), ks=int(m["ks"]), segs=m["segs"],
                        threads=int(opt.get("threads", 4)))
    Fh, Fl = s.residual(zh, zl)
    F = np.asarray(Fh) + np.asarray(Fl)
    tc, th = lowD_dd.tails(s, zh, zl, nodes, M)
    print(f"{path}: kc {m['kc']} |F| {np.abs(F).max():.3e} tail_c {tc:.1e} tail_h {th:.1e}")
    rows = F[:4 * M].reshape(4, M)
    for j, (f, par) in enumerate(zip("pmac", ("odd", "odd", "even", "even"))):
        row = rows[j]
        if par == "odd":
            c = np.abs(np.fft.rfft(np.r_[row, -row]) / M)
            k, a = np.arange(1, len(c), 2), c[1::2]
        else:
            c = np.abs(np.fft.rfft(np.r_[row, row]) / M)
            k, a = np.arange(0, len(c), 2), c[0::2]
        bands = " ".join(f"{lo}-{lo + 39}:{a[(k >= lo) & (k < lo + 40)].max():.1e}" for lo in range(0, M // 2, 40))
        top = np.argsort(a)[::-1][:5]
        print(f"  {f} ({par}) max {np.abs(row).max():.2e}; max amplitude by harmonic band {bands}")
        print("     top harmonics: " + " ".join(f"{int(k[i])}:{a[i]:.1e}" for i in top))
