"""Control: a state that reproduces its recorded |F| (a designed chart, h and h' stored in its meta), read with h and h' moved by
rounding-sized amounts. Shows how far a platform's last-bit difference in h, h' moves |F|.
    PYTHONPATH=SITE python h_perturb.py HPDIR STATE.npz OUT.json [--threads N]"""
import json
import os
import sys

HPD = os.path.abspath(sys.argv[1])
sys.path[:0] = [HPD, os.path.join(HPD, "i1153")]
import numpy as np  # noqa: E402
import pilot  # noqa: E402
from hpkernel.driver import load  # noqa: E402

a = sys.argv
threads = int(a[a.index("--threads") + 1]) if "--threads" in a else 4
zh, zl, meta, segs_t, iv = pilot.start_state(*load(a[2]))
ch = pilot.Chart(zh, zl, meta, threads, float(meta["A"]), float(meta["kappa"]), 0, 1e-30, 0.05, segs_t, iv, print)
bl = ch.b + 1
M = int(meta["M"])
o0, o1 = 4 * M * bl, 4 * M * (bl + 1)
h0, hp0 = ch.h.copy(), ch.hp.copy()


def read(h, hp):
    ch.h, ch.hp = np.asarray(h, float), np.asarray(hp, float)
    ch.set(0)
    fh, fl = ch.s.residual(zh, zl)
    f = np.abs(np.asarray(fh) + np.asarray(fl))
    return dict(F=float(f.max()), F_tilted_block=float(f[o0:o1].max()), F_other=float(np.delete(f, np.arange(o0, o1)).max()))


rng = np.random.default_rng(1)
out = {"as_stored": read(h0, hp0)}
for tag, nu in (("ulp_noise_1", 1), ("ulp_noise_4", 4), ("ulp_noise_16", 16)):
    out[tag] = read(h0 + rng.integers(-nu, nu + 1, M) * np.spacing(np.abs(h0)), hp0 + rng.integers(-nu, nu + 1, M) * np.spacing(np.abs(hp0)))
out["meta"] = dict(state=os.path.basename(a[2]), M=M, block=bl, valley=meta.get("valley"), rev=pilot.git_rev(), hpdir=HPD)
json.dump(out, open(a[3], "w"), indent=1)
print(json.dumps(out, indent=1))
