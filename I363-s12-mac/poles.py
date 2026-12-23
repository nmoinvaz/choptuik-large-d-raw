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
        # Use the band corner on the actual contour's sheet as the initial state for the straight line.
        key = (lo / CE.DMIN, a / CE.DMIN)
        cm.corner[key] = Y
        ev = cm.local_ev(*key)
        for fraction in (0.5, 0.25, 0.75):
            start = (lo + fraction * (hi - lo)) * r1 * np.exp(1j * (a + fraction * (b - a)))
            p, ok, size, step = SG.newton_pole(ev, start, r1)
            inside = lo <= abs(p) / r1 <= hi and a <= np.angle(p) <= b
            print(f"  start {fraction} ok {ok} inside {inside} rho {abs(p)/r1:.9g} theta {np.angle(p):.9g} |Q| {size:.3g} step {step:.3g}")
            if ok and inside:
                poles.append(p)
                break
    unique = SG.dedupe(poles, r1, tol=1e-4)
    print(f"distinct located in lower band {len(unique)}")
    for p in unique:
        dist = min(abs(CE.contour_samples(pcs, n=1000) - p / r1))
        print(f"xi/r1 {p/r1} sampled distance {dist:.6g}")
