#!/usr/bin/env python3
"""#1177 rerun: B1 to B4 graded by the frozen rules of I1177-win2/criteria_rerun.md (b3deeed0c), on the grid with the two held-out
points, from the points' records, logs and sv.py (kfreeze 3) rows. Nothing is tuned here: every constant below is the one written
before the run (criteria_rerun.md, rerun_choice.md).

    python3 grade_1177.py --raw RAWREPO_I1177 [--mutate none|delta|sigma|gain|kstar] [--json OUT]

RAW = the rerun's folder, with D259.903/ and D259.0/ (record.jsonl, run.log, jump/ks_gate.log, sv/sv_kf3.csv); the pilot's rows are read
from the reference clone of the raw repository (PILOT, and the D 263 row of I1087-mm5). Exit 0 when B1 to B4 all pass.

Mutations (each must flip its own criterion): delta (Delta at D_a + 1e-18: B1), gain (gain at D_b x 100: B3), kstar (rc 1 at D_a: B2),
sigma (sigma_min,Delta at D_a x 0.01: B4 reads FOLD).
"""
import csv
import json
import math
import os
import re
import sys

import mpmath as mp

sys.path.insert(0, "D:/choptuik-i1178g/hp/i1087")
from held_control import fold_fit  # noqa: E402

mp.mp.dps = 60
PILOT = "D:/choptuik-i1169-raw-ref"
W = 259.90330383            # the order-130 fold (#829); #903's re-planned chain: 259.90361142
TAU = 0.1                   # a mode carries Delta when its share is at least this
NEW = {                      # the held-out points: the ladder's prediction and bar E (rerun_choice.md section 2)
    "259.903": dict(D=259.903, pred="1.683406259712713297992749530497685059456", E=7.09e-20),
    "259.0": dict(D=259.0, pred="1.683542639689176417291821731359891201126", E=7.75e-20),
}
PILOT_SV = {250.0: f"{PILOT}/I1177-mm5/D250/sv/sv_kf3.csv",
            255.05502977642467: f"{PILOT}/I1177-mm5/D255.05502977642467/sv/sv_kf3.csv",
            258.06797467813294: f"{PILOT}/I1177-mm5/D258.06797467813294/sv/sv_kf3.csv",
            259.89943950473935: f"{PILOT}/I1177-mm5/D259.89943950473935/sv/sv_kf3.csv",
            263.0: f"{PILOT}/I1087-mm5/D263/sv/sv_kf3.csv"}


def last_row(path):
    return list(csv.DictReader(open(path)))[-1]


def modes(row, w=6):
    """[(sigma, share, harmonic)] of the w weakest modes of an sv_kf3 row"""
    out = []
    for i in range(1, w + 1):
        if f"sigma{i}" in row and row[f"sigma{i}"] != "":
            out.append((float(row[f"sigma{i}"]), float(row[f"share{i}"]), row[f"harm{i}"]))
    return out


def sigma_delta(ms, tau=TAU):
    """(sigma_Delta, sigma_min_Delta, number of carrying modes): the Delta-share-weighted harmonic mean over the modes with share >= tau,
    and the smallest sigma among them (criteria section 1)"""
    c = [(s, h) for s, h, _ in ms if h >= tau]
    if not c:
        return None, None, 0
    num = sum(h ** 2 for s, h in c)
    den = sum(h ** 2 / s ** 2 for s, h in c)
    return (num / den) ** 0.5, min(s for s, h in c), len(c)


def read_point(raw, name):
    P = os.path.join(raw, f"D{name}")
    rec = [json.loads(l) for l in open(os.path.join(P, "record.jsonl")) if l.strip()][-1]
    run = open(os.path.join(P, "run.log")).read()
    rc = re.findall(r"kstar rc (\d+)", run)
    gate = [l for l in open(os.path.join(P, "jump", "ks_gate.log")) if "octo-double residual change" in l]
    gate_change = float(re.search(r"change ([0-9.e+-]+) \(bar", gate[-1]).group(1))
    sv = last_row(os.path.join(P, "sv", "sv_kf3.csv"))
    return dict(Delta=mp.mpf(rec["Delta"]), err_sum=float(rec["err_sum"]), err_xcheck_M=float(rec["err_xcheck_M"] or 0.0),
                F=float(rec["F_check"]), kstar_rc=int(rc[-1]) if rc else None, gate_change=gate_change,
                gain=float(sv["gain"]), modes=modes(sv), conv=sv["converged"] == "True", sv_kf=sv["kfreeze"])


def main(argv):
    raw = argv[argv.index("--raw") + 1]
    mut = argv[argv.index("--mutate") + 1] if "--mutate" in argv else "none"
    pts = {}
    for D, p in PILOT_SV.items():
        r = last_row(p)
        pts[D] = dict(gain=float(r["gain"]), modes=modes(r), conv=r["converged"] == "True", pilot=True)
    new = {}
    for name, c in NEW.items():
        n = read_point(raw, name)
        n.update(c)
        if "--pred-from-record" in argv:      # plumbing test on stand-in data only: the prediction is the record's own Delta
            n["pred"] = mp.nstr(n["Delta"], 50)
        new[name] = n
    # the controls' mutations
    if mut == "delta":
        new["259.903"]["Delta"] += mp.mpf("1e-18")
    if mut == "gain":
        new["259.0"]["gain"] *= 100
    if mut == "kstar":
        new["259.903"]["kstar_rc"] = 1
    if mut == "sigma":
        m = new["259.903"]["modes"]
        new["259.903"]["modes"] = [(s * 0.01, h, hh) if i == 2 else (s, h, hh) for i, (s, h, hh) in enumerate(m)]   # mode 3 (the first carrying one) x 0.01
    for name, n in new.items():
        pts[n["D"]] = dict(gain=n["gain"], modes=n["modes"], conv=n["conv"], pilot=False)
    out = {"mutate": mut}
    ok_all = True

    def say(s=""):
        print(s)

    # B1 and B2
    say("B1 |Delta_direct - Delta_pred| <= E + err_sum")
    b1 = True
    for name, n in new.items():
        d = abs(n["Delta"] - mp.mpf(n["pred"]))
        bar = n["E"] + n["err_sum"]
        ok = float(d) <= bar
        b1 &= ok
        say(f"  D {name}: Delta {mp.nstr(n['Delta'], 30)}, prediction {n['pred'][:34]}: difference {float(d):.3e}, bar {bar:.3e} (E {n['E']:.2e} + err_sum {n['err_sum']:.2e}): {'ok' if ok else 'BAD'}")
    say("B2 final octo-double |F| <= 1e-48; k* rc 0; ks gate change <= 1e-64; err_xcheck_M <= err_sum")
    b2 = True
    for name, n in new.items():
        oks = (n["F"] <= 1e-48, n["kstar_rc"] == 0, n["gate_change"] <= 1e-64, n["err_xcheck_M"] <= n["err_sum"])
        b2 &= all(oks)
        say(f"  D {name}: |F| {n['F']:.2e}, k* rc {n['kstar_rc']}, ks gate change {n['gate_change']:.2e}, err_xcheck_M {n['err_xcheck_M']:.2e} <= err_sum {n['err_sum']:.2e}: "
            f"{'ok' if all(oks) else 'BAD ' + str(oks)}")
    # B3
    say("B3 at kfreeze 3: gain, sigma_1, sigma_2 within 25% of the laws; sigma_Delta within [0.5, 2] x the 250/263 interpolation; a carrying mode exists")
    sd = {D: sigma_delta(p["modes"]) for D, p in pts.items()}
    d250, d263 = 250.0, 263.0
    b3 = True
    trend_ok = {}
    for D in sorted(pts):
        p = pts[D]
        G = 1.1818e9 * math.exp(0.00506 * (263 - D))
        S = 3.548e-10 * math.exp(-0.00647 * (263 - D))
        s1, s2 = p["modes"][0][0], p["modes"][1][0]
        trend_ok[D] = all(abs(x / y - 1) <= 0.25 for x, y in ((p["gain"], G), (s1, S), (s2, S)))
    if not trend_ok[d250]:
        say("  the D 250 state's sv row disagrees with the trend by more than 25%: the trend is replaced by the interpolation between D 250 and 263")
    for name, n in new.items():
        D = n["D"]
        p = pts[D]
        G = 1.1818e9 * math.exp(0.00506 * (263 - D))
        S = 3.548e-10 * math.exp(-0.00647 * (263 - D))
        s1, s2 = p["modes"][0][0], p["modes"][1][0]
        sdD, smin, nc = sd[D]
        lo, hi = sd[d250][0], sd[d263][0]
        interp = math.exp(math.log(lo) + (math.log(hi) - math.log(lo)) * (D - d250) / (d263 - d250))
        checks = dict(gain=abs(p["gain"] / G - 1) <= 0.25, sigma1=abs(s1 / S - 1) <= 0.25, sigma2=abs(s2 / S - 1) <= 0.25,
                      sigma_delta=sdD is not None and 0.5 <= sdD / interp <= 2.0, carrying=nc >= 1, converged=p["conv"])
        b3 &= all(checks.values())
        say(f"  D {name}: gain {p['gain']:.4e} (law {G:.4e}, ratio {p['gain'] / G:.3f}), sigma_1 {s1:.4e} sigma_2 {s2:.4e} (law {S:.4e}, ratios {s1 / S:.3f} {s2 / S:.3f}), "
            f"sigma_Delta {sdD:.4e} (interpolation {interp:.4e}, ratio {sdD / interp:.3f}; {nc} carrying modes, sigma_min,Delta {smin:.4e}), sv converged {p['conv']}: "
            f"{'ok' if all(checks.values()) else 'BAD ' + str({k: v for k, v in checks.items() if not v})}")
    # B4
    say("B4 no fold: (b) fold_fit on sigma_min,Delta^2 and gain^-2 at every D, (c) R at the D below W within 0.01, (d) Newton at the D nearest below W")
    Ds = sorted(pts)
    fits = {}
    for key, f in (("sigma_min,Delta^2", lambda D: sd[D][1] ** 2), ("gain^-2", lambda D: pts[D]["gain"] ** -2)):
        Dst, c, rmax = fold_fit(Ds, [f(D) for D in Ds])
        fits[key] = Dst
        say(f"  fit {key} on {len(Ds)} D: D* {Dst:.4f}, |D* - W| {abs(Dst - W):.3f}, largest relative residual {rmax:.2e}")
    ref = 255.05502977642467
    near = [D for D in Ds if D < W and W - D <= 0.01]
    R = {}
    for D in near:
        R[D] = (sd[D][1] / sd[ref][1], (pts[ref]["gain"] / pts[D]["gain"]))
        say(f"  R at D {D:.7g}: sigma_min,Delta {R[D][0]:.4f}, 1/gain {R[D][1]:.4f} (relative to D 255.055)")
    nearest_below = max(D for D in Ds if D < W)
    below = [n for n in new.values() if n["D"] == nearest_below]
    newton_ok = all(n["F"] <= 1e-48 for n in below)      # (d): Newton reaches the final octo-double |F| <= 1e-48 at the D nearest below W
    fold = any(abs(Dst - W) <= 2.0 for Dst in fits.values()) or any(min(r) <= 0.1 for r in R.values()) or not newton_ok
    sure = all(abs(Dst - W) >= 5.0 for Dst in fits.values()) and all(min(r) >= 0.3 for r in R.values())
    # (a) the planted test is run by planted_fold_1177.py on the grid; its verdict is read from its output file when given
    pa = None
    if "--planted-out" in argv:
        t = open(argv[argv.index("--planted-out") + 1]).read()
        pa = "PASS" in t.splitlines()[-1] or "PASS" in t
    b4 = "FOLD" if fold else ("PASS" if sure and pa else "INCONCLUSIVE")
    say(f"  (a) the planted test on this grid: {pa if pa is not None else 'not given'}; (d) Newton at D {nearest_below}: {'ok' if newton_ok else 'FAILS'}")
    say(f"  B4: {b4} (FOLD if any |D* - W| <= 2.0 or any R <= 0.1 or Newton fails; PASS needs every |D* - W| >= 5.0, every R >= 0.3 and (a))")
    say("B5 stays as the pilot passed it (no #603 row at the new D).")
    out.update(B1=b1, B2=b2, B3=b3, B4=b4, fits=fits, R={str(k): v for k, v in R.items()})
    say(f"verdict: B1 {'PASS' if b1 else 'FAIL'}, B2 {'PASS' if b2 else 'FAIL'}, B3 {'PASS' if b3 else 'FAIL'}, B4 {b4}")
    if "--json" in argv:
        json.dump(out, open(argv[argv.index("--json") + 1], "w"), indent=1)
    return 0 if (b1 and b2 and b3 and b4 == "PASS") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
