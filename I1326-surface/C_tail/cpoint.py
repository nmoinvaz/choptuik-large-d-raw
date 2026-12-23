"""Part C's checks and table, from each point's rel/release_ls.jsonl and rls.log. A point's folder is D<value> or
D<value>_moved.

    python cpoint.py check DIR      exit 1: 13, 15 or 17 not released, |h17's change| above |h15's|, a final |F| above
                                    1e-30, or a start Delta that is not the CSV's M 32 row (moved: not 1e-10 from it)
    python cpoint.py floor DIR      print the lowest of 13, 15, 17 that accepted a step and was not released;
                                    exit 1 when none
    python cpoint.py h19 DIR        exit 0 when h17 moves Delta by more than 1e-14, else 1
    python cpoint.py same DIR DIR2  DIR2 is the moved start of DIR: exit 1 when its top harmonic is not released, when
                                    Delta after it differs from DIR's after the same harmonic by more than 1e-15, or
                                    when the two starts are not 1e-10 apart
    python cpoint.py table DIR...   the table

--mutate=order|resid|row|moved breaks one input, to show that the check fails. --csv FILE: second_solution.csv.
"""
import csv
import json
import os
import re
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60
args = sys.argv[1:]
mutate, path_csv = "", os.path.join(os.path.dirname(os.path.abspath(__file__)), "second_solution.csv")
for a in list(args):
    if a.startswith("--mutate="):
        mutate = a.split("=", 1)[1]
        args.remove(a)
    elif a.startswith("--csv="):
        path_csv = a.split("=", 1)[1]
        args.remove(a)


def row(d):
    with open(path_csv, encoding="utf-8") as fh:
        hit = [r for r in csv.DictReader(fh) if (r["solution"], r["D"], r["M"], r["released"]) == ("second", d, "32", "13")]
    v = Decimal(hit[0]["Delta"])
    return v + Decimal("1e-30") if mutate == "row" else v


def point(folder):
    name = os.path.basename(os.path.normpath(folder))
    log = os.path.join(folder, "rls0.log")  # a release continued from a saved step: the stopped run's log has the start
    log = log if os.path.exists(log) else os.path.join(folder, "rls.log")
    text = open(log, encoding="utf-8").read()
    p = dict(name=name, D=re.match(r"D(\d+)", name).group(1), moved=name.endswith("_moved"),
             start=Decimal(re.search(r"^release_ls from .*Delta ([0-9.]+)", text, re.M).group(1)), h={})
    settle = os.path.join(folder, "settle.log")
    if os.path.exists(settle):  # the release started from the settled state: the moved start is settle.log's
        head = open(settle, encoding="utf-8").read()
        p["start"] = Decimal(re.search(r"^moved start Delta ([0-9.]+)", head, re.M).group(1))
    with open(os.path.join(folder, "rel", "release_ls.jsonl"), encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            if "outer" not in r:
                continue
            k = r["harm"]
            for j in [j for j in p["h"] if j > k]:  # a resumed harmonic: the ones above it are run again
                del p["h"][j]
            if k not in p["h"]:
                before = p["h"][max(p["h"])]["after"] if p["h"] else p["start"]
                p["h"][k] = dict(before=before, after=before, released=False)
            h = p["h"][k]
            h["after"] = Decimal(r["Delta"]) if "Delta" in r else h["after"]
            h["F"] = r["F_new"] if "F_new" in r else r["F"]
            h["released"] = h["released"] or bool(r.get("done"))
    return p


def change(p, k):
    return p["h"][k]["after"] - p["h"][k]["before"]


def check(folder):
    p, bad = point(folder), []
    for k in (13, 15, 17):
        if k not in p["h"] or not p["h"][k]["released"]:
            bad.append(f"h{k} not released")
    if not bad:
        c15, c17 = abs(change(p, 15)), abs(change(p, 17))
        if mutate == "order":
            c17 = 2 * c15
        if c17 > c15:
            bad.append(f"|h17 change| {float(c17):.2e} above |h15 change| {float(c15):.2e}")
    bar = 1e-200 if mutate == "resid" else 1e-30
    for k, h in p["h"].items():
        if not h["F"] <= bar:
            bad.append(f"h{k} ends at |F| {h['F']:.2e}, above {bar:g}")
    off = p["start"] - row(p["D"])
    if p["moved"] and not Decimal("0.5e-10") < abs(off) < Decimal("1.5e-10"):
        bad.append(f"start Delta is {float(off):+.2e} from the M 32 row, not 1e-10")
    if not p["moved"] and off != 0:
        bad.append(f"start Delta is {float(off):+.2e} from the M 32 row")
    worst = max(h["F"] for h in p["h"].values()) if p["h"] else float("nan")
    print(f"check {p['name']}: " + ("; ".join(bad) if bad else f"pass, largest final |F| {worst:.2e}"))
    return 1 if bad else 0


def same(a, b):
    pa, pb = point(a), point(b)
    k = max(pb["h"], default=None)
    if k not in pa["h"]:
        print(f"same {pa['name']} {pb['name']}: no harmonic to compare: FAIL")
        return 1
    da, db = pa["h"][k]["after"], pb["h"][k]["after"] + (Decimal("2e-15") if mutate == "moved" else 0)
    off, done = pb["start"] - pa["start"], pb["h"][k]["released"]
    ok = done and abs(da - db) <= Decimal("1e-15") and Decimal("0.5e-10") < abs(off) < Decimal("1.5e-10")
    print(f"same {pa['name']} {pb['name']}: starts {float(off):+.2e} apart; after h{k} ({'' if done else 'not '}released) "
          f"the Deltas differ by {float(db - da):+.2e}, bar 1e-15: {'pass' if ok else 'FAIL'}")
    return 0 if ok else 1


def table(folders):
    print("| D | M 32 with h13 | M 48 after h13 | change | after h15 | change | after h17 | change |")
    print("|---|---|---|---|---|---|---|---|")
    extra = []
    for f in folders:
        p = point(f)
        cells = [p["D"], f"{p['start']:.24f}"]
        for k in (13, 15, 17):
            cells += [f"{p['h'][k]['after']:.24f}", f"{float(change(p, k)):+.2e}"] if k in p["h"] else ["", ""]
        print("| " + " | ".join(cells) + " |")
        extra += [f"D {p['D']}: h{k} {p['h'][k]['after']:.24f}, change {float(change(p, k)):+.2e}, "
                  f"{'released' if p['h'][k]['released'] else 'not released'}" for k in p["h"] if k > 17]
    print("\n".join(extra))
    return 0


if args[0] == "check":
    sys.exit(check(args[1]))
if args[0] == "floor":
    p = point(args[1])
    open_ = [k for k in (13, 15, 17) if k in p["h"] and not p["h"][k]["released"] and p["h"][k]["after"] != p["h"][k]["before"]]
    print(open_[0] if open_ else "")
    sys.exit(0 if open_ else 1)
if args[0] == "h19":
    p = point(args[1])
    sys.exit(0 if 17 in p["h"] and abs(change(p, 17)) > Decimal("1e-14") else 1)
if args[0] == "same":
    sys.exit(same(args[1], args[2]))
sys.exit(table(args[1:]))
