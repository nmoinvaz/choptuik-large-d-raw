"""Tables of the drop-one move check of I1125-mac (python3 summarize_drop.py). Every number posted comes from here.
Reads dropbar_<ladder>.json (dropbar run), real_<ladder>_drop.json (real run with --shift=10 --dropbar) and, for the
regression, real_<ladder>_bar_d896.json (the leave-one-out rerun before the drop-one check)."""
import json
import math
import os

H = os.path.dirname(os.path.abspath(__file__))
TR = ["T1", "T2", "T3", "T4", "T5"]
LAD = ["x20", "x21"]
CLS = ["no quote", "dropped", "check 1", "check 2", "drop-one move", "moved only", "not fired"]


def load(n):
    p = os.path.join(H, n)
    return json.load(open(p)) if os.path.exists(p) else None


def pct(v, num=999):
    v = sorted(v)
    return v[min(len(v) - 1, (len(v) * num + 999) // 1000 - 1)] if v else float("nan")


print("## Calibration: m_i = (Delta(1e6) without point i - Delta(1e6)) / E, 2000 Gaussian seeds per truth, no shift")
for lk in LAD:
    d = load("dropbar_%s.json" % lk)
    if d is None or "bars" not in d:
        continue
    pts = d["points"]
    print("\n### %s: q99.9 of |m_i| in units of E by truth; bar B_i = the largest, rounded up to two significant figures" % lk)
    print("| D | " + " | ".join(TR) + " | B_i | binding | its halves | median (binding) | max (binding) | drop-one unquoted (all truths) |")
    print("|---|" + "---|" * (len(TR) + 6))
    for pi, D in enumerate(pts):
        q = [d["truths"][k]["per_point"][pi]["q999"] for k in TR]
        kb = TR[max(range(len(TR)), key=lambda j: q[j])]
        pb = d["truths"][kb]["per_point"][pi]
        un = sum(d["truths"][k]["per_point"][pi]["unquoted"] for k in TR)
        print("| %g | %s | %.3g | %s | %.3f, %.3f | %.3f | %.2f | %d |" % (
            D, " | ".join("%.3f" % x for x in q), d["bars"]["%g" % D], kb, pb["q999_half"][0], pb["q999_half"][1], pb["med"],
            pb["max"], un))
    tot = sum(d["truths"][k]["quoted_seeds"] for k in TR)
    fam = sum(d["truths"][k]["family_exceed"] for k in TR)
    famu = sum(d["truths"][k]["family_exceed_or_unquoted"] for k in TR)
    nq = sum(d["truths"][k]["no_quote"] for k in TR)
    print("\nwhole-ladder no quote: %d seeds (left out of every count); seeds counted: %d" % (nq, tot))
    print("false alarms per point (|m_i| > B_i), each point over its counted seeds: %d of %d points-seeds; the per-point rate "
          "is %.3f%% over the %d points" % (
              sum(sum(d["truths"][k]["exceed_by_point"]) for k in TR), tot * len(pts),
              100.0 * sum(sum(d["truths"][k]["exceed_by_point"]) for k in TR) / (tot * len(pts)), len(pts)))
    print("false alarms by seed (some |m_i| > B_i): %d of %d = %.2f%% (or a drop-one fit unquoted: %d)" % (
        fam, tot, 100.0 * fam / tot, famu))
    print("| truth | seeds counted | seeds with some |m_i| > B_i | or a drop-one fit unquoted | exceed by point (D order) |")
    print("|---|---|---|---|---|")
    for k in TR:
        t = d["truths"][k]
        print("| %s | %d | %d | %d | %s |" % (k, t["quoted_seeds"], t["family_exceed"], t["family_exceed_or_unquoted"],
                                          ", ".join("%d" % x for x in t["exceed_by_point"])))
    # control: the bars halved must fire many more seeds (the check can fail)
    for f in (0.5, 0.25):
        c = 0
        for k in TR:
            for r in d["truths"][k]["m"]:
                if r is None:
                    continue
                c += any(x is not None and abs(x) > f * d["bars"]["%g" % D] for x, D in zip(r, pts))
        print("control: bars x %.2f: seeds with some |m_i| above: %d of %d" % (f, c, tot))

print("\n## Unshifted real records")
for lk in LAD:
    r = load("real_%s_drop.json" % lk)
    if r is None:
        continue
    print("%s: drop-one moves in units of E (m / B): %s; max m / B %.3f; unrun %s; run ok (all checks) %s" % (
        lk, ", ".join("%s %+.3f / %.2g" % (D, m, r["drop_bars"][D]) for D, m in r["drop"].items()), r["drop_ratio"],
        [D for D, m in r["drop"].items() if m is None], r["ok"]))

print("\n## P7 rerun: each point of the real ladder moved by +-10 sigma, with the drop-one check")
for lk in LAD:
    r = load("real_%s_drop.json" % lk)
    if r is None:
        continue
    c = r["control"]
    rows = c["cases"]
    print("\n### %s (leave-one-out bar %.1f at D >= %g; drop-one bars per point)" % (lk, c["bar"], c["dmin"]))
    print("classes of %d cases: %s" % (len(rows), ", ".join("%s %d" % (k, c["classes"][k]) for k in CLS)))
    big = [x for x in rows if x["D"] >= 896]
    print("cases at D >= 896: %d; by a check %d (of which drop-one %d); moved only %d; not fired %d" % (
        len(big), sum(1 for x in big if x["cls"] in ("dropped", "check 1", "check 2", "drop-one move", "no quote")),
        sum(1 for x in big if x["cls"] == "drop-one move"), sum(1 for x in big if x["cls"] == "moved only"),
        sum(1 for x in big if x["cls"] == "not fired")))
    v = "BAD" if any(x["cls"] == "not fired" for x in big) else "WATCH" if any(x["cls"] == "moved only" for x in big) else "OK"
    print("verdict at D >= 896: %s" % v)
    old = load("real_%s_bar_d896.json" % lk)["control"]["cases"]
    om = {(x["D"], x["sign"]): x for x in old}
    print("| D | sign | class | before | move (E) | E shifted / E | move (shifted E) | max m/B | at D | loo max | check 1 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for x in rows:
        o = om[(x["D"], x["sign"])]["cls"]
        if x.get("move") is None:
            print("| %g | %+d | %s | %s | | | | | | | |" % (x["D"], x["sign"], x["cls"], o))
        else:
            print("| %g | %+d | %s | %s | %+.2f | %.2f | %+.2f | %.2f | %g | %.2f | %.2f |" % (
                x["D"], x["sign"], x["cls"], o, x["move_in_E"], x["Et_shift"] / r["Et"], x["move_in_Es"], x["drop_ratio"],
                x["drop_at"] or 0, x["loo_max"], x["check1"]))
    mo = [x for x in rows if om[(x["D"], x["sign"])]["cls"] == "moved only"]
    caught = [x for x in mo if x["cls"] == "drop-one move"]
    print("the %d cases that were moved only before: caught by the drop-one move %d; moved only still %d (%s)" % (
        len(mo), len(caught), len(mo) - len(caught), ", ".join("%g %+d: move %+.2f E, max m/B %.2f" % (
            x["D"], x["sign"], x["move_in_E"], x["drop_ratio"]) for x in mo if x["cls"] != "drop-one move") or "none"))
    chg = [x for x in rows if x["cls"] != om[(x["D"], x["sign"])]["cls"] and om[(x["D"], x["sign"])]["cls"] != "moved only"]
    print("cases whose class changed other than from moved only: %s" % (", ".join("%g %+d: %s -> %s" % (
        x["D"], x["sign"], om[(x["D"], x["sign"])]["cls"], x["cls"]) for x in chg) or "none"))
    bad = 0
    for x in rows:
        o = om[(x["D"], x["sign"])]
        if (x.get("move") is None) != (o.get("move") is None):
            bad += 1
        elif x.get("move") is not None:
            bad += any(abs(x[k] - o[k]) > 1e-12 * max(1, abs(o[k])) for k in ("move", "loo_max", "check1", "fwd_max"))
    print("regression: move, leave-one-out max, check 1 and forward max agree with the run before in %d of %d cases" % (
        len(rows) - bad, len(rows)))
    print("the drop-one move m_i / B_i at its largest, per case, by D (moved-only before): %s" % ", ".join(
        "%g%+d: %.2f at %g" % (x["D"], x["sign"], x["drop_ratio"], x["drop_at"] or 0) for x in mo))
    print("the shifted fit's own E against the unshifted one, over the moved-only cases: %.2f to %.2f; the move in units of "
          "the shifted fit's own E: %.2f to %.2f" % (min(x["Et_shift"] for x in mo) / r["Et"], max(x["Et_shift"] for x in mo) / r["Et"],
                                                    min(abs(x["move_in_Es"]) for x in mo), max(abs(x["move_in_Es"]) for x in mo)))

print("\n## Is the shifted quote's own E enough? Cases at D >= 896 with a quote, the move in units of the shifted fit's own E")
for lk in LAD:
    r = load("real_%s_drop.json" % lk)
    rows = [x for x in r["control"]["cases"] if x["D"] >= 896 and x.get("move") is not None]
    over = [x for x in rows if abs(x["move_in_Es"]) > 1]
    print("%s: %d quoted cases at D >= 896; |move| > the shifted fit's own E in %d: %s; largest |move| / shifted E %.2f; "
          "of those, moved only before: %d" % (
              lk, len(rows), len(over), ", ".join("%g %+d: %.2f (class %s, max m/B %.2f)" % (
                  x["D"], x["sign"], abs(x["move_in_Es"]), x["cls"], x["drop_ratio"]) for x in over) or "none",
              max(abs(x["move_in_Es"]) for x in rows), sum(1 for x in over if x["cls"] == "moved only")))

print("\n## Cost of catching the moved-only cases by a lower drop-one bar")
print("For each moved-only case the drop-one move at its own point, |m_i| (units of the shifted fit's E), and the share of "
      "calibration seeds (counted seeds of each truth) with |m_i| above it at that point; a bar at |m_i| would fire on them.")
for lk in LAD:
    r = load("real_%s_drop.json" % lk)
    d = load("dropbar_%s.json" % lk)
    pts = d["points"]
    print("\n### %s" % lk)
    print("| case | class | |m_i| own point | " + " | ".join("%s above" % k for k in TR) + " | B_i |")
    print("|---|---|---|" + "---|" * (len(TR) + 1))
    for x in r["control"]["cases"]:
        if x["cls"] != "moved only":
            continue
        key = "%g" % x["D"]
        m = abs(x["drop"][key])
        pi = pts.index(x["D"])
        cells = []
        for k in TR:
            rows = [q for q in d["truths"][k]["m"] if q is not None and q[pi] is not None]
            cells.append("%d of %d" % (sum(1 for q in rows if abs(q[pi]) > m), len(rows)))
        print("| %g %+d | %s | %.3f | %s | %.2g |" % (x["D"], x["sign"], x["cls"], m, " | ".join(cells), d["bars"][key]))
