"""Tables of the E-inflation check, the calibrated forward z and the P7 coverage classes of I1125-mac
(python3 summarize_ecal.py). Every number posted comes from here. Reads ecal_<ladder>.json (ecal run), real_<ladder>_ecal.json
(real run with --shift=10 --dropbar --ecal) and, for the regression and the old classes, real_<ladder>_drop.json."""
import json
import os

H = os.path.dirname(os.path.abspath(__file__))
TR = ["T1", "T2", "T3", "T4", "T5"]
LAD = ["x20", "x21"]
CLS = ["no quote", "dropped", "check 1", "check 2", "drop-one move", "E inflation", "forward", "coverage miss", "covered"]


def load(n):
    p = os.path.join(H, n)
    return json.load(open(p)) if os.path.exists(p) else None


print("## Calibration: E / E_ref and the forward z, 2000 Gaussian seeds per truth, no shift")
for lk in LAD:
    d = load("ecal_%s.json" % lk)
    if d is None or "E_bar" not in d:
        continue
    fp = d["fwd_points"]
    print("\n### %s: E_ref = %.4e (median of E over the quoted seeds of all truths); B_E = %g" % (lk, d["Eref"], d["E_bar"]))
    print("| truth | counted | no quote | median E / E_ref | q99.9 | q99.9 halves | max | seeds above B_E |")
    print("|---|---|---|---|---|---|---|---|")
    for k in TR:
        t = d["truths"][k]
        e = t["E"]
        print("| %s | %d | %d | %.3f | %.3f | %.3f, %.3f | %.2f | %d |" % (
            k, e["counted"], t["no_quote"], e["med"], e["q999"], e["q999_half"][0], e["q999_half"][1], e["max"], t["e_exceed"]))
    print("\nforward z, per point: fits run / q99.9 of |z| over them (counted seeds only)")
    print("| D | " + " | ".join(TR) + " | B_i | binding | seeds above B_i (all truths) |")
    print("|---|" + "---|" * (len(TR) + 3))
    for pi, D in enumerate(fp):
        cells = []
        for k in TR:
            f = d["truths"][k]["fwd"][pi]
            cells.append("%d / %s%s" % (f["counted"], "-" if f["counted"] == 0 else "%.2f" % f["q999"],
                                        "" if f["counted"] >= d["mincount"] or f["counted"] == 0 else " (<%d)" % d["mincount"]))
        key = "%g" % D
        print("| %g | %s | %g%s | %s | %d |" % (D, " | ".join(cells), d["fwd_bars"][key], " (uncalibrated)" if D in d["fwd_uncalibrated"] else "",
                                              d["fwd_binding"].get(key, "-"), sum(d["truths"][k]["fwd_exceed_by_point"][pi] for k in TR)))
    tot = sum(d["truths"][k]["quoted_seeds"] for k in TR)
    ex = sum(d["truths"][k]["e_exceed"] for k in TR)
    fx = sum(d["truths"][k]["fwd_exceed"] for k in TR)
    ax = sum(d["truths"][k]["any_exceed"] for k in TR)
    print("\nfalse alarms by seed: E above B_E %d of %d = %.2f%%; some forward |z_i| above B_i %d = %.2f%%; either %d = %.2f%%" % (
        ex, tot, 100.0 * ex / tot, fx, 100.0 * fx / tot, ax, 100.0 * ax / tot))
    print("forward fits unrun (quoted seeds, per truth and point): " + "; ".join(
        "%s %s" % (k, "/".join("%d" % d["truths"][k]["fwd"][pi]["unrun"] for pi in range(len(fp)))) for k in TR) + " (D " + ", ".join(
            "%g" % x for x in fp) + ")")
    cols = {k: d["truths"][k]["cols"] for k in TR}
    for f in (0.5, 0.25):
        ce = cf = 0
        for k in TR:
            for c in cols[k]:
                if c["E"] is None:
                    continue
                ce += c["E"] / d["Eref"] > f * d["E_bar"]
                cf += any(x is not None and x > f * d["fwd_bars"]["%g" % D] for x, D in zip(c["fz"], fp))
        print("control: bars x %.2f: seeds with E / E_ref above %d, with some forward |z_i| above %d (of %d)" % (f, ce, cf, tot))

print("\n## Real records, unshifted")
for lk in LAD:
    r = load("real_%s_ecal.json" % lk)
    if r is None:
        continue
    e = r["ecal"]
    fz = r["fwd"]
    print("%s: E %.4e = %.3f of E_ref %.4e, bar %g: %s; forward z / B_i: %s; max z / B %.3f at D %g; unrun %s; all checks ok %s" % (
        lk, r["Et"], r["E_ratio"], e["Eref"], e["E_bar"], "PASS" if r["E_ratio"] <= e["E_bar"] else "FAIL",
        ", ".join("%s %+.3f / %g" % (D, z, e["fwd_bars"]["%g" % float(D)]) for D, z in fz.items() if z is not None),
        r["fwd_ratio"], r["fwd_at"] or 0, [D for D, z in fz.items() if z is None] or "none", r["ok"]))

print("\n## P7 with the calibrated bars: each point of the real ladder moved by +-10 sigma")
for lk in LAD:
    r = load("real_%s_ecal.json" % lk)
    if r is None:
        continue
    old = load("real_%s_drop.json" % lk)
    om = {(x["D"], x["sign"]): x for x in old["control"]["cases"]}
    c = r["control"]
    rows = c["cases"]
    e = r["ecal"]
    print("\n### %s (B_E %g, E_ref %.4e; leave-one-out bar %.1f at D >= %g)" % (lk, e["E_bar"], e["Eref"], c["bar"], c["dmin"]))
    print("classes of %d cases: %s" % (len(rows), ", ".join("%s %d" % (k, c["classes"][k]) for k in CLS)))
    big = [x for x in rows if x["D"] >= 896]
    print("cases at D >= 896: %d; by a check (no quote, dropped, check 1, check 2, drop-one, E inflation, forward) %d; "
          "coverage miss %d; covered %d" % (
              len(big), sum(1 for x in big if x["cls"] not in ("coverage miss", "covered")),
              sum(1 for x in big if x["cls"] == "coverage miss"), sum(1 for x in big if x["cls"] == "covered")))
    mo = [x for x in rows if om[(x["D"], x["sign"])]["cls"] == "moved only"]
    print("\nthe %d cases that were moved only (move above the unshifted E, no check fired) before" % len(mo))
    print("| D | sign | class | E shifted / E_ref | / B_E | move (shifted E) | coverage miss | forward z max / B | forward unrun | move (E) |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for x in mo:
        print("| %g | %+d | %s | %.2f | %.2f | %+.2f | %s | %.2f at %g | %s | %+.2f |" % (
            x["D"], x["sign"], x["cls"], x["E_ratio"], x["E_ratio"] / e["E_bar"], x["move_in_Es"], "YES" if x["cov_miss"] else "no",
            x["fwd_ratio"], x["fwd_at"] or 0, ", ".join(str(D) for D in x["fwd_unrun"]) or "none", x["move_in_E"]))
    ex = [x for x in mo if x["E_ratio"] > e["E_bar"]]
    print("exceed B_E: %d of %d; the lowest E shifted / E_ref is %.2f (= %.2f x B_E) at %s; the highest %.2f" % (
        len(ex), len(mo), min(x["E_ratio"] for x in mo), min(x["E_ratio"] for x in mo) / e["E_bar"],
        ", ".join("%g %+d" % (x["D"], x["sign"]) for x in mo if x["E_ratio"] == min(y["E_ratio"] for y in mo)),
        max(x["E_ratio"] for x in mo)))
    ec = load("ecal_%s.json" % lk)
    lo = min(x["E_ratio"] for x in mo)
    print("a bar low enough to fire on all %d (E / E_ref %.2f) would fire on this share of the unshifted planted seeds: %s" % (
        len(mo), lo, ", ".join("%s %.1f%%" % (k, 100.0 * sum(1 for c in ec["truths"][k]["cols"] if c["E"] is not None
                                                          and c["E"] / ec["Eref"] > lo) / ec["truths"][k]["quoted_seeds"]) for k in TR)))
    print("not above B_E: %s" % (", ".join("%g %+d (%.2f x B_E, class %s)" % (x["D"], x["sign"], x["E_ratio"] / e["E_bar"], x["cls"])
                                         for x in mo if x["E_ratio"] <= e["E_bar"]) or "none"))
    print("coverage misses at D >= 896 (|move| above the shifted fit's own E), any class: %s" % (", ".join(
        "%g %+d: %.2f E, class %s" % (x["D"], x["sign"], abs(x["move_in_Es"]), x["cls"]) for x in big if x.get("cov_miss")) or "none"))
    unq = [x for x in rows if x.get("move") is not None]
    print("fires by check over the %d quoted cases (any class): E inflation %d, forward (calibrated) %d, forward (old bar 10, "
          "unrun counted as a fire) %d, drop-one %d, check 2 %d" % (
              len(unq), sum(1 for x in unq if x["E_fire"]), sum(1 for x in unq if x["fwd_fire_cal"]),
              sum(1 for x in unq if x["fwd_fire"]), sum(1 for x in unq if x.get("drop_ratio", 0) > 1 or x.get("drop_unrun")),
              sum(1 for x in unq if x["loo_max"] > c["bar"] and x["D"] >= c["dmin"])))
    print("forward fits unrun among the quoted cases: %d of %d cases have at least one" % (
        sum(1 for x in unq if x["fwd_unrun"]), len(unq)))
    low = [x for x in rows if x["D"] < 896 and x.get("move") is not None]
    print("D < 896 quoted cases (%d): E shifted / E_ref %.2f to %.2f; E inflation fires on %d" % (
        len(low), min(x["E_ratio"] for x in low), max(x["E_ratio"] for x in low), sum(1 for x in low if x["E_fire"])))
    bad = 0
    for x in rows:
        o = om[(x["D"], x["sign"])]
        if (x.get("move") is None) != (o.get("move") is None):
            bad += 1
        elif x.get("move") is not None:
            bad += any(abs(x[k] - o[k]) > 1e-12 * max(1, abs(o[k])) for k in ("move", "loo_max", "check1", "fwd_max", "drop_ratio"))
    print("regression: move, check 1, leave-one-out max, forward max and drop-one ratio agree with the drop-one rerun in %d of %d "
          "cases" % (len(rows) - bad, len(rows)))
    print("\nall quoted cases at D >= 896, by D")
    print("| D | sign | class | E / E_ref | fwd z / B | move (shifted E) | loo max | drop m/B | was |")
    print("|---|---|---|---|---|---|---|---|---|")
    for x in big:
        if x.get("move") is None:
            print("| %g | %+d | %s | | | | | | %s |" % (x["D"], x["sign"], x["cls"], om[(x["D"], x["sign"])]["cls"]))
        else:
            print("| %g | %+d | %s | %.2f | %.2f | %+.2f | %.2f | %.2f | %s |" % (
                x["D"], x["sign"], x["cls"], x["E_ratio"], x["fwd_ratio"], x["move_in_Es"], x["loo_max"], x["drop_ratio"],
                om[(x["D"], x["sign"])]["cls"]))
