"""Refine poles inside occupied rectangles on the sheet followed by the contour."""
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path.cwd()))
import complex_amp_sector as S
from complex_amp_sector import CE, SG

folder = Path(__file__).resolve().parent
records = S.R.read_records(folder.parent / "I363-circle3-sprite/R12K16/sector_R12_K16_12.jsonl")
indices = [i for i, q in enumerate(records) if q["stage"] == "fail"][-2:]
for i in indices:
    trial = records[i]
    x, r1 = complex(*trial["x"]), trial["r1"]
    hist = [(complex(*q["x"]), np.array([complex(*v) for v in q["u"]]), S.du_of(q))
            for q in records[:i] if q["stage"] == "arc c"][-2:]
    u = S.J.predictor(hist, x)
    cn = S.Contours(trial["contour"])
    lat = SG.Lateral(*S.point_state(x, u, r1), r1, -1, fa=0.7)
    pcs = CE.pieces(cn.spec)
    rects = CE.band_rects(pcs, S.BAND)
    nodes = CE.contour_nodes(lat, pcs, rects)
    cm = CE.Cells(lat)
    poles = []
    print(f"arg {np.angle(x):.12f}")
    for idx, (cr, ct, lo, hi, a, b) in enumerate(rects):
        Y, _ = CE.edge(lat, nodes[idx], "ray", cr * r1, lo * r1, ct)
        Y, _ = CE.edge(lat, Y, "arc", ct, a, lo * r1)
        mm, W = CE.rect_loop(lat, Y, lo, hi, a, b)
        status = CE.status_of(mm, W)
        if status == "clear":
            continue
        print(f"rectangle {idx} {status} rho {lo:g}..{hi:g} theta {a:g}..{b:g} mm {mm:.5g} W {W:.5g}")
        for low, high in zip(np.linspace(lo, hi, 11)[:-1], np.linspace(lo, hi, 11)[1:]):
            Yl, _ = CE.edge(lat, Y, "ray", lo*r1, low*r1, a) if low > lo else (Y, None)
            for left, right in zip(np.linspace(a, b, 6)[:-1], np.linspace(a, b, 6)[1:]):
                corner, _ = CE.edge(lat, Yl, "arc", a, left, low*r1) if left > a else (Yl, None)
                submm, subW = CE.rect_loop(lat, corner, low, high, left, right)
                if CE.status_of(submm, subW) == "clear":
                    continue
                key = (low / CE.DMIN, left / CE.DMIN)
                cm.corner[key] = corner
                ev = cm.local_ev(*key)
                start = (low + high) * 0.5 * r1 * np.exp(0.5j * (left + right))
                p, ok, size, step = SG.newton_pole(ev, start, r1, cap=0.005)
                inside = low <= abs(p)/r1 <= high and left <= np.angle(p) <= right
                print(f"  subcell {low:g}..{high:g} {left:g}..{right:g} mm {submm:.4g} W {subW:.4g} ok {ok} inside {inside} rho {abs(p)/r1:.10g} theta {np.angle(p):.10g} |Q| {size:.3g} step {step:.3g}")
                if ok and inside:
                    poles.append(p)
    unique = SG.dedupe(poles, r1, tol=1e-4)
    print(f"distinct located in lower band {len(unique)}")
    for p in unique:
        dist = min(abs(CE.contour_samples(pcs, n=1000) - p / r1))
        print(f"xi/r1 {p/r1} sampled distance {dist:.6g}")
