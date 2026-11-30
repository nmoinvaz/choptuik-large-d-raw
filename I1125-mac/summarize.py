"""Tables of I1125-mac from the run files in this folder (python3 summarize.py). Every number posted comes from here."""
import json, math, os, sys
H = os.path.dirname(os.path.abspath(__file__))
TR = ["T1", "T2", "T3", "T4", "T5"]


def load(n):
    return json.load(open(os.path.join(H, n)))


pl = load("planted_main.json")
pl["ladders"].update(load("planted_x22.json")["ladders"])
print("## P1/P2: coverage at D = 1e6 (covered of 20 validation seeds), sys columns, E 90th percentile / |error| 90th")
print("| ladder | F0 | Ft | " + " | ".join(TR) + " | sys | worst E90 | worst err90 |")
print("|---|---|---|" + "---|" * 8)
for lk in ["x20", "x21", "x22", "x23", "x24", "x21w", "x23w", "x24w"]:
    r = pl["ladders"][lk]
    t = r["truths"]
    print("| %s | %.3f | %.3f | %s | %s | %.1e | %.1e |" % (
        lk, r["F0"], r["Ft"], " | ".join("%d" % t[k]["cov_val"] for k in TR),
        "ok" if all(t[k]["sys_ok"] for k in TR) else "MISS", max(t[k]["Et90"] for k in TR), max(t[k]["err90"] for k in TR)))
cells = [(lk, k) for lk, r in pl["ladders"].items() for k in TR]
print("\nP1 cells OK: %d of %d; min coverage %d; tight (E/10) control falls in %d of %d cells" % (
    sum(pl["ladders"][lk]["truths"][k]["P1"] for lk, k in cells), len(cells),
    min(pl["ladders"][lk]["truths"][k]["cov_val"] for lk, k in cells),
    sum(pl["ladders"][lk]["truths"][k]["cov_tight_val"] < pl["ladders"][lk]["truths"][k]["cov_val"] for lk, k in cells),
    len(cells)))
print("worst E90 over all cells %.2e (P2 bar 1e-20)" % max(pl["ladders"][lk]["truths"][k]["Et90"] for lk, k in cells))
print("\n## P5 planted: validation seeds with an alarm (|z| > 10) of 20, max |z|, and cases not run")
print("| ladder | mode | " + " | ".join(TR) + " |")
print("|---|---|" + "---|" * 5)
for lk, r in pl["ladders"].items():
    for m in ("loo", "fwd"):
        h = {k: r["held"]["%s %s" % (m, k)] for k in TR}
        print("| %s | %s | %s |" % (lk, m, " | ".join("%d alarms, max %.2f, unrun %d" % (
            h[k]["alarm_cols"], h[k]["z_max"], h[k]["unchecked"]) for k in TR)))
p6 = load("planted_p6_Dt1e5.json")
r = p6["ladders"]["x20"]
print("\n## P6: Dt = 1e5 judged against the truth at 1e6, x20: covered %s; |error| 90th %s" % (
    [r["truths"][k]["cov_val"] for k in TR], ["%.1e" % r["truths"][k]["err90"] for k in TR]))
print("\n## Real data")
print("| run | Delta_inf | E0 | Delta(1e6) | Et | Ft | check 1 | LOO max | fwd max |")
print("|---|---|---|---|---|---|---|---|---|")
for n in ("real_x20", "real_x21", "real_x21w"):
    d = load(n + ".json")
    lm = max(abs(z) for z in d["loo"].values() if z is not None)
    fm = max(abs(z) for z in d["fwd"].values() if z is not None)
    print("| %s | %s | %.2e | %s | %.2e | %.3f | %.2f | %.2f | %.2f |" % (
        n, d["Delta_inf"], d["E0"], d["Delta_t"], d["Et"], d["Ft"], d["check1"], lm, fm))
a, b = load("real_x20.json"), load("real_x21.json")
import mpmath as mp
mp.mp.dps = 40
print("\nDelta(1e6) - Delta_inf (x20): %s" % mp.nstr(mp.mpf(a["Delta_t"]) - mp.mpf(a["Delta_inf"]), 8))
print("x21 - x20 at 1e6: %s (x20 bar %.2e, x21 bar %.2e)" % (mp.nstr(mp.mpf(b["Delta_t"]) - mp.mpf(a["Delta_t"]), 3), a["Et"], b["Et"]))
print("x20 P3:", a["P3"])
print("\nforward D 20000 (from the 20 below):", b["fwd_detail"]["20000"])
for n in ("real_x20", "real_x21", "real_x21w", "real_x20_s100", "real_x21_s100"):
    d = load(n + ".json")
    c = d["control"]
    nf = [x for x in c["cases"] if not x["fired"]]
    print("\n## P7 %s: shift +-%g sigma: fires %d of %d; not fired: %s" % (
        n, c["k"], len(c["cases"]) - len(nf), len(c["cases"]),
        ", ".join("%g%+d (%.2f E)" % (x["D"], x["sign"], x["move_in_E"]) for x in nf)))
    fir = [x for x in c["cases"] if x["fired"] and x.get("move") is not None and "fired" in x]
    kinds = {}
    for x in c["cases"]:
        for f in x["fired"]:
            kinds[f.split(" ")[0] + (" " + f.split(" ")[1] if f.startswith("no") else "")] = kinds.get(f.split(" ")[0] + (" " + f.split(" ")[1] if f.startswith("no") else ""), 0) + 1
    print("  fired by: %s" % kinds)
    ml = [x for x in c["cases"] if x["fired"] and x.get("loo_max") is not None]
    if ml:
        print("  with a quote, max leave-one-out |z| over cases %.2f; max check 1 %.2f" % (
            max(x["loo_max"] for x in ml), max(x["check1"] for x in ml)))
