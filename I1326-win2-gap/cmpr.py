"""B3, C3 and |r1| per radius at the probe points: python cmpr.py"""
import glob, json, os
for A, w in (("6.45", "1.4"), ("6.55", "1.4"), ("6.65", "1.4"), ("6.75", "1.4"), ("6.85", "1.4"), ("7.05", "1.4"), ("6.45", "2.1"), ("6.65", "2.2")):
    out = []
    old = sorted(glob.glob(f"gap2_r012/pts/p{float(A):.6f}_{float(w):.6f}_*.json"))
    for tag, f in [("r12", old[-1] if old else "")] + [(t, f"diag/{A}_{w}_{t}.json") for t in ("r15", "r18", "r20")]:
        if not os.path.exists(f):
            continue
        d = json.load(open(f))
        p = d.get("p_tuned", d["p_last"])[2:]
        out.append(f"{tag} {float(p[0]):.6f} {float(p[1]):+.6f}{'' if d['status'] == 'converged' else ' (' + d['status'] + ')'} |r1| {abs(complex(*map(float, d['r1']))):.1e}")
    print(A, w, "; ".join(out))
