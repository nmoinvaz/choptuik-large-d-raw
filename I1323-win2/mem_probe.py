# peak memory of one determinant of form S's rate problem, for the choice of D 32000's run (#1323)
import os, subprocess, sys, time
sys.path.insert(0, ".")
import mpmath as mp, numpy as np
from form_s_gamma import det_s, make_solver_s
from octo_corrector import load_o
path, threads, lam = sys.argv[1], int(sys.argv[2]), sys.argv[3]
with mp.workdps(60):
    z8, m = load_o(path)
    s = make_solver_s(mp.mpf(m.get("D_str", repr(m["D"]))), int(m["M"]), list(m["nodes"]), kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=threads, kfreeze=23,
                      segs=m["segs"], mob=float(m.get("hmob", 0.0)))
    z = [np.ascontiguousarray(p) for p in z8[:4]]
    t = time.time(); r = det_s(s, z, mp.mpf(lam), 0); t = time.time() - t
pk = subprocess.run(["powershell", "-NoProfile", "-Command", f"(Get-Process -Id {os.getpid()}).PeakWorkingSet64"], capture_output=True, text=True).stdout.strip()
print(f"{os.path.basename(path)} ks {m['ks']} threads {threads}: peak {int(pk) / 1e9:.2f} GB, {t:.0f} s, lndet {r[1]:.6f}", flush=True)
