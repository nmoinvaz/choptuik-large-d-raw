"""Distance of log2 of the series scales' arguments to the rounding boundary (a half-integer), over the node sets of the stored
low-D states. The series scale is 2^round(log2 x) (multidouble dd.rs `pow2_near`) for x = nodes[0] (centre) and x = 1 - nodes[-1]
(horizon); a libm whose log2 is off by less than the margin cannot change the scale. Margin in units of |log2 x| 2^-53, the
rounding of an f64 log2 of that size; exact (mpmath, 60 digits) apart from that unit.
    cd <hp dir> && python log2_margin.py
"""
import glob, json, sys
import numpy as np
import mpmath as mp
mp.mp.dps = 60
sys.path.insert(0, ".")
import highm_check as H
seen = {}
for p in sorted(glob.glob("data/lowD_states/*.npz")):
    try:
        m = json.loads(str(np.load(p)["meta"]))
    except Exception:
        continue
    seen.setdefault(tuple(m["nodes"]), []).append(p)
print(len(seen), "distinct node sets in", sum(len(v) for v in seen.values()), "states")
worst = None
for nodes, ps in seen.items():
    for name, x in (("centre, nodes[0]", nodes[0]), ("horizon, 1 - nodes[-1]", 1 - mp.mpf(nodes[-1]))):
        l = mp.log(mp.mpf(x), 2)
        marg = abs((l - mp.floor(l)) - mp.mpf(1) / 2)
        rel = float(marg / (abs(l) * mp.mpf(2) ** -53))
        if worst is None or rel < worst[0]:
            worst = (rel, name, float(x), float(l), len(ps))
print("smallest margin, units of |log2 x| 2^-53: %.3g (%s, x = %.6g, log2 x = %.6f, %d states)" % worst)
s, zh, zl, m = H.solver_at(48, 1)
print("M 48 scales (series_scale 0, 1):", s.series_scale(0), s.series_scale(1), "for x =", m["nodes"][0], 1 - m["nodes"][-1])
