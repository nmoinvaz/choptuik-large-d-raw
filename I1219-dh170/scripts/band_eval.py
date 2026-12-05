#!/usr/bin/env python3
"""#1219 trace: the ladder fit's value at the D of data/ladder_fit_band.csv, by hp/i1087/predict.py's real-record path (rule unchanged), with the
target D chosen by --mode:
    dec     mpf(D_str) at ladder_fit.py's 60 digits: the decimal of the string, as predict.py builds its targets
    float   mpf(float(D_str)): the double a reader of the table gets
    up/down dec +/- one ulp of float(D_str) (control C1)
    sqrt2   2000 sqrt(2) and 4000 sqrt(2) at 60 digits on the two rows that name them, dec on the rest (hypothesis H2)
    python3 -I band_eval.py HP_DIR RAW/I1098-mac-a/ladder_records BAND.csv --mode=dec --out=FILE.json [--rows=D_str,D_str,...] [--t 0] [--shift=N]
--rows takes D strings of the band file. --shift=N moves the D of the ladder record number N (0-based) by one ulp before the fit (control C3).
Writes, per row, the value to 60 digits, the central candidate, h and s as predict.py computes them, and the D evaluated at (60 digits).
"""
import csv
import json
import math
import os
import sys
import time

opt = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
pos = [a for a in sys.argv[1:] if not a.startswith("--")]
HPDIR, FOLDER, BAND = os.path.abspath(pos[0]), pos[1], pos[2]
sys.argv = [sys.argv[0]]
sys.path.insert(0, HPDIR)
sys.path.insert(0, os.path.join(HPDIR, "i1087"))
import predict as P  # noqa: E402  (sets ladder_fit's 60 digits and 256 bits)
import ladder_fit as LF  # noqa: E402
import mpmath as mp  # noqa: E402
from flint import arb, ctx  # noqa: E402


def target(ds, mode):
    d = mp.mpf(ds)
    f = float(ds)
    if mode == "dec":
        return d
    if mode == "float":
        return mp.mpf(f)
    if mode in ("up", "down"):
        return d + (1 if mode == "up" else -1) * mp.mpf(math.ulp(f))
    if mode == "sqrt2":
        for k in (2000, 4000):
            if abs(f - k * math.sqrt(2)) < 1e-6:
                return mp.mpf(k) * mp.sqrt(2)
        return d
    raise SystemExit("mode " + mode)


def main():
    t0 = time.time()
    mode = opt.get("mode", "dec")
    band = list(csv.DictReader(open(BAND)))
    want = opt.get("rows")
    if want:
        ws = want.split(",")
        band = [r for r in band if r["D"] in ws]
        assert len(band) == len(ws), "rows not found: %s" % sorted(set(ws) - {r["D"] for r in band})
    tg = [target(r["D"], mode) for r in band]
    keys = [mp.nstr(t, 10) for t in tg]
    assert len(set(keys)) == len(keys), "two targets share a 10-digit key (predict.py keys its results by it)"
    P.TARGETS[:] = tg
    pts = LF.full_points([FOLDER])
    L = sorted(pts)
    ys = [LF.a(pts[d][0]) for d in L]
    sig = [pts[d][1] for d in L]
    if "shift" in opt:
        j = int(opt["shift"])
        L[j] = L[j] + math.ulp(L[j])                                  # moves the D the fit uses, not the record's Delta or sigma
    print("[%s] %d ladder records (D %s), %d targets; setup %.0f s" % (mode, len(L), ",".join("%g" % d for d in L), len(tg), time.time() - t0), flush=True)
    O, OT = P.ops_all(L, [arb(1) / arb(x) for x in sig])
    print("operators %.0f s" % (time.time() - t0), flush=True)
    real = P.predict_real(L, ys, sig, O, OT)
    assert real is not None, "the rule quotes nothing"
    out = dict(mode=mode, records_D=L, records_D_str=[pts[d][4] for d in sorted(pts)], D0=real["D0"], central_inf=list(real["central_inf"]), rows=[])
    for r, t, k in zip(band, tg, keys):
        x = real["at"][k]
        out["rows"].append(dict(D_str=r["D"], use=r["use"], D_eval=mp.nstr(t, 40), Delta=x["value"].mid().str(60, radius=False), h=x["h"], s=x["s"],
                                central=list(x["central"]), range=x["range"]))
    json.dump(out, open(opt["out"], "w"), indent=1, default=str)
    print("done %.0f s; written %s" % (time.time() - t0, opt["out"]), flush=True)


if __name__ == "__main__":
    main()
