"""Tables of the leave-one-out bar and the P7 rerun of I1125-mac (python3 summarize_loobar.py). Every number posted
comes from here. Reads loobar_<ladder>.json (loobar run) and real_<ladder>_bar_<all|d896>.json (real run with --shift=10)."""
import json
import math
import os

H = os.path.dirname(os.path.abspath(__file__))
TR = ["T1", "T2", "T3", "T4", "T5"]
LAD = ["x20", "x21"]
TAGS = [("all", "all points D >= D0 (bar of record)"), ("d896", "points D >= max(D0, 896) (added after the pilot)")]


def load(n):
    return json.load(open(os.path.join(H, n)))


def pct(v, num):
    v = sorted(v)
    return v[min(len(v) - 1, (len(v) * num + 999) // 1000 - 1)] if v else float("nan")


print("## Calibration: M = largest leave-one-out |z| per seed, 2000 Gaussian seeds per truth, no shift")
for tag, label in TAGS:
    print("\n### %s" % label)
    print("| ladder | truth | counted | no quote | unrun | median | q99.9 | q99.9 halves | max | seeds > 10 | seeds > B |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for lk in LAD:
        if not os.path.exists(os.path.join(H, "loobar_%s.json" % lk)):
            continue
        d = load("loobar_%s.json" % lk)
        if "bar_" + tag not in d:
            continue
        for k in TR:
            t = d["truths"][k][tag]
            print("| %s | %s | %d | %d | %d | %.2f | %.2f | %.2f, %.2f | %.2f | %d | %d |" % (
                lk, k, t["counted"], t["no_quote"], t["unrun"], t["med"], t["q999"], t["q999_half"][0], t["q999_half"][1],
                t["max"], t["above10"], t["fa"]))
        print("| %s | bar B | | | | | **%.1f** | | | | %d of %d |" % (
            lk, d["bar_" + tag], sum(d["truths"][k][tag]["fa"] for k in TR), sum(d["truths"][k][tag]["counted"] for k in TR)))

print("\n### Where the large M arises (all points D >= D0): share of seeds whose largest |z| is at each D, per truth")
for lk in LAD:
    if not os.path.exists(os.path.join(H, "loobar_%s.json" % lk)):
        continue
    d = load("loobar_%s.json" % lk)
    L = d["D"]
    for k in TR:
        cnt = {}
        for r in d["truths"][k]["cols"][:d["truths"][k]["n"]]:
            if r["quoted"] and not r["unrun"]:
                v = r["z"]
                m = max(x for x in v if x is not None)
                cnt[L[v.index(m)]] = cnt.get(L[v.index(m)], 0) + 1
        top = sorted(cnt.items(), key=lambda t: -t[1])[:4]
        print("  %s %s: %s" % (lk, k, ", ".join("D %g: %d" % t for t in top)))

print("\n## P7 rerun: each point of the real ladder moved by +-10 sigma")
CLS = ["no quote", "dropped", "check 1", "check 2", "moved only", "not fired"]
for lk in LAD:
    for tag, label in TAGS:
        n = "real_%s_bar_%s.json" % (lk, tag)
        if not os.path.exists(os.path.join(H, n)):
            continue
        r = load(n)
        c = r["control"]
        rows = c["cases"]
        print("\n### %s, %s, bar %.1f" % (lk, label, c["bar"]))
        print("classes of %d cases: %s" % (len(rows), ", ".join("%s %d" % (k, c["classes"][k]) for k in CLS)))
        big = [x for x in rows if x["D"] >= 896]
        print("cases at D >= 896: %d; by a check %d; moved only %d; not fired %d" % (
            len(big), sum(1 for x in big if x["cls"] in ("dropped", "check 1", "check 2", "no quote")),
            sum(1 for x in big if x["cls"] == "moved only"), sum(1 for x in big if x["cls"] == "not fired")))
        v = "BAD" if any(x["cls"] == "not fired" for x in big) else "WATCH" if any(x["cls"] == "moved only" for x in big) else "OK"
        print("verdict at D >= 896: %s" % v)
        print("| D | sign | class | move (E) | check 1 | loo max | fwd max | D0 |")
        print("|---|---|---|---|---|---|---|---|")
        for x in rows:
            if x.get("move") is None:
                print("| %g | %+d | %s | | | | | |" % (x["D"], x["sign"], x["cls"]))
            else:
                print("| %g | %+d | %s | %+.2f | %.2f | %.2f | %.2f | %g |" % (
                    x["D"], x["sign"], x["cls"], x["move_in_E"], x["check1"], x["loo_max"], x["fwd_max"], x["D0"]))
        print("real records' own check 2: max |z| %.2f (bar %.1f): %s" % (
            r["loo_max"] if "loo_max" in r else max(abs(z) for d, z in r["loo"].items() if z is not None and d >= max(r["D0"], c.get("dmin", 0))),
            c["bar"], "PASS" if r["ok"] else "FAIL"))

print("\n## Regression and the cost of catching the moved-only cases")
for lk in LAD:
    old = load("real_%s.json" % lk)["control"]["cases"]
    new = load("real_%s_bar_all.json" % lk)["control"]["cases"]
    bad = 0
    for o, n in zip(old, new):
        if (o["D"], o["sign"]) != (n["D"], n["sign"]) or (o.get("move") is None) != (n.get("move") is None):
            bad += 1
        elif o.get("move") is not None:
            bad += any(abs(o[k] - n[k]) > 1e-12 * max(1, abs(o[k])) for k in ("move", "loo_max", "check1", "fwd_max"))
    print("%s: the first P7 run (bar 10) and this run agree in move, check 1, leave-one-out max and forward max in %d of %d "
          "cases" % (lk, len(old) - bad, len(old)))
for lk in LAD:
    mo = [x for x in load("real_%s_bar_d896.json" % lk)["control"]["cases"] if x["cls"] == "moved only"]
    zmin = min(x["loo_max"] for x in mo)
    d = load("loobar_%s.json" % lk)
    print("%s: the %d moved-only cases have leave-one-out max (D >= 896) from %.2f to %.2f; a bar of %.2f would catch all of "
          "them and false-alarm on seeds above it: %s" % (
              lk, len(mo), zmin, max(x["loo_max"] for x in mo), zmin, ", ".join(
                  "%s %d of %d" % (k, sum(1 for m in d["truths"][k]["d896"]["M"] if m > zmin - 1e-9),
                                   d["truths"][k]["d896"]["counted"]) for k in TR)))
