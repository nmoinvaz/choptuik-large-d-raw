"""Tables for REPORT.md (#1223): step 1's shift-and-bar table, the ladder records' cross-check, the best choice per harmonic,
and D 50000's floor-level shifts in two runs. Post-hoc descriptive: no verdict comes from this file.
    python3 -I extras.py SHIFTS.csv RAW
"""
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import predict as P  # noqa: E402

RECORDS = {10000: "I1098-mac-a/ladder_records/D10000/direct_s.jsonl", 20000: "I1098-mac-a/ladder_records/D20000/direct_s.jsonl",
           50000: "I1098-mm5/ladder/D50000/record/direct_s.jsonl"}


def main(path, raw):
    rows = list(csv.DictReader(open(path)))
    tab = {}
    for r in rows:
        if int(r["harm"]) in P.HARMS and r["outcome"] in ("released", "floor"):
            tab.setdefault(int(r["D"]), {})[int(r["harm"])] = dict(shift=float(r["shift"]), taken=float(r["taken"]),
                                                                  pending=float(r["pending"]), outcome=r["outcome"], steps=int(r["steps"]))
    B = P.BAR
    print("## Table 1: own shift s_n per D (M 48 tail), Delta units and in units of B = 2.1e-25 (theta = 0.01 B = 2.1e-27)\n")
    print("| n | " + " | ".join(f"D {D}" for D in sorted(tab)) + " |")
    print("|---|" + "---|" * len(tab))
    for n in P.HARMS:
        cells = []
        for D in sorted(tab):
            c = tab[D].get(n)
            cells.append("not closed" if c is None else f"{c['shift']:+.3e} ({abs(c['shift']) / B:.2e} B; {c['steps']} step{'s' if c['steps'] != 1 else ''}, {c['outcome']})")
        print(f"| h{n} | " + " | ".join(cells) + " |")
    print("\n## Table 2: the stored ladder records' bars (D 32000 and D 100000 have no record yet)\n")
    print("| D | err_resid | err_tail | err_sum | record per_harmonic change (taken) vs this reader's taken |")
    print("|---|---|---|---|---|")
    for D, rel in RECORDS.items():
        rec = json.loads(open(os.path.join(raw, rel)).readline())
        per = rec["per_harmonic"]
        cmp_ = []
        for n in P.HARMS:
            mine = tab[D].get(n, {}).get("taken")
            theirs = per.get(f"h{n}", {}).get("change")
            if mine is None or theirs is None:
                continue
            # D 50000's record is from the h19-fixed state: its h19 change is the rerun's taken step, the tail's reader has 0
            cmp_.append(f"h{n} {mine:+.3e} / {theirs:+.3e}")
        print(f"| {D} | {rec['err_resid']:.4e} | {rec['err_tail']:.4e} | {rec['err_sum']:.4e} | " + "; ".join(cmp_) + " |")
    print("\n## Table 3: log-slope of |s_n| in D between consecutive far points (d ln|s| / d ln D), and the sign sequence\n")
    print("| n | slopes (10000-20000, 20000-32000, 32000-50000) | signs by D 10000, 20000, 32000, 50000 |")
    print("|---|---|---|")
    import math
    for n in P.HARMS:
        ds = sorted(D for D in tab if n in tab[D])
        sl = []
        for a, b in zip(ds[:-1], ds[1:]):
            sa, sb = tab[a][n]["shift"], tab[b][n]["shift"]
            sl.append(f"{a}->{b}: {math.log(abs(sb) / abs(sa)) / math.log(b / a):+.2f}" + ("" if sa * sb > 0 else " (sign flips)"))
        sg = "".join(("-" if tab[D][n]["shift"] < 0 else "+") if n in tab[D] else "?" for D in (10000, 20000, 32000, 50000))
        print(f"| h{n} | " + "; ".join(sl) + f" | {sg} |")
    print("\n## Table 4: hindcast D 50000, best choice per harmonic (what an oracle that picks the best fit for each n would score)\n")
    train = {D: {n: v["shift"] for n, v in t.items()} for D, t in tab.items() if D in (10000, 20000, 32000)}
    act = {n: v["shift"] for n, v in tab[50000].items()}
    pred = P.predict(train, 50000)
    print("| n | actual | best choice | its prediction | miss / B | needs < 0.01 | pass |")
    print("|---|---|---|---|---|---|---|")
    for n in P.HARMS:
        best = min((c for c in P.CHOICES if pred[c].get(n) is not None), key=lambda c: abs(pred[c][n] - act[n]))
        m = abs(pred[best][n] - act[n]) / B
        print(f"| h{n} | {act[n]:+.3e} | {best} {P.NAMES[best]} | {pred[best][n]:+.3e} | {m:.3e} | 0.01 | {'yes' if m < 0.01 else 'NO'} |")
    print("\n## Table 6: rule (b)'s fall |s_19 / s_17| per D\n")
    print("| D | |s_17| | |s_19| | fall |")
    print("|---|---|---|---|")
    for D in (10000, 20000, 50000):
        a, b = abs(tab[D][17]["shift"]), abs(tab[D][19]["shift"])
        print(f"| {D} | {a:.4e} | {b:.4e} | {b / a:.4e} |")
    print("\n## Table 5: D 50000's late shifts in two runs of the same stages (tail log; the rerun that took h19's step)\n")
    fix = [json.loads(l.replace("NaN", "null")) for l in open(os.path.join(raw, "I1146-mm5/h19fix2/release_ls.jsonl")) if l.strip()]
    print("| stage | tail log: own shift s_n (untaken pending - carried) | rerun from h19-converged state: first record's dDelta_full | rerun: what was taken (Delta move) |")
    print("|---|---|---|---|")
    from decimal import Decimal
    prev = Decimal(next(r for r in rows if r["D"] == "50000" and r["harm"] == "17")["delta_after"])
    for n in (19, 21, 23):
        recs = [r for r in fix if r["harm"] == n]
        first = recs[0]["dDelta_full"]
        acc = [r for r in recs if r.get("accepted")]
        moved = (Decimal(acc[-1]["Delta"]) - prev) if acc else Decimal(0)
        if acc:
            prev = Decimal(acc[-1]["Delta"])
        note = " (all of it h19's untaken pending)" if n == 19 else ""
        print(f"| h{n} | {tab[50000][n]['shift']:+.3e}{note} | {first:+.3e} | {float(moved):+.3e} |")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
