"""Per-harmonic own shifts of the far points' M 48 tail (#1223), read from release_ls.jsonl.

Own parser: shares the definition of #1146's release_shifts.py (shift = taken + pending - carried) and no code with it.
    taken   = Delta after the stage's last accepted step - Delta before the stage (40-digit strings, Decimal)
    pending = dDelta_full of the stage's closing record ("done" or "ddelta_floor"), never applied
    carried = the previous stage's pending in the chain
D is read from the log's "D <value>," token as Fraction(Decimal(text)).

    python3 -I shifts.py RAW OUT.csv [--mutate=carried]
RAW is a raw-data checkout holding the folders below. Writes OUT.csv (one row per D and harmonic) and prints it.
Exit 0 always; the cross-check against #1146's CSVs is `check_reader.py`.
"""
import csv
import json
import os
import re
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60

CHAINS = {
    "10000": ["I1098-dh170/ladder/D10000/tail_a"],
    "20000": ["I1098-mm5/ladder/D20000/tail", "I1098-mm5/ladder/D20000/tail_nk"],
    "32000": ["I1098-dh610/ladder/D32000/tail"],
    "50000": ["I1098-mm5/ladder/D50000/tail"],
    "100000": ["I1098-win2/ladder/D100000/tail"],
}
FIX = "I1146-mm5/h19fix2"  # D 50000's rerun that takes h19's pending step


def read_jsonl(path):
    out = []
    if not os.path.exists(path):
        return out
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if line:
                out.append(json.loads(line.replace("NaN", "null")))
    return out


def start_of(path):
    """(D as Fraction, start Delta as Decimal) from a release_ls log's first line."""
    with open(path) as fh:
        for line in fh:
            m = re.match(r"release_ls from (\S+): D (\S+), Delta (\S+),", line)
            if m:
                return Fraction(Decimal(m.group(2))), Decimal(m.group(3))
    raise ValueError(f"no start line in {path}")


def read_chain(raw, folders, mutate=""):
    D, delta0 = start_of(os.path.join(raw, folders[0], "rls.log"))
    recs = []
    for f in folders:
        recs += [dict(r, _f=f) for r in read_jsonl(os.path.join(raw, f, "release_ls.jsonl"))]
    stages, order = {}, []
    delta, carried = delta0, Decimal(0)
    for r in recs:
        k = r["harm"]
        if k not in stages:
            stages[k] = dict(harm=k, steps=0, outcome="running", pending=Decimal(0), carried=carried,
                             delta_before=delta, delta_after=delta, outer_last=-1, folders=[])
            order.append(k)
        s = stages[k]
        if r["_f"] not in s["folders"]:
            s["folders"].append(r["_f"])
        s["outer_last"] = r["outer"]
        if r.get("accepted"):
            s["steps"] += 1
            delta = Decimal(r["Delta"])
            s["delta_after"] = delta
        elif r.get("done") is True:
            s["outcome"] = "released"
            s["pending"] = Decimal(repr(r["dDelta_full"]))
            carried = s["pending"]
        elif "ddelta_floor" in r:
            s["outcome"] = "floor"
            s["pending"] = Decimal(repr(r["dDelta_full"]))
            carried = s["pending"]
    rows = []
    for k in order:
        s = stages[k]
        s["taken"] = s["delta_after"] - s["delta_before"]
        c = Decimal(0) if mutate == "carried" else s["carried"]
        s["shift"] = s["taken"] + s["pending"] - c
        s["D"] = D
        rows.append(s)
    return rows


def fix_row(raw, tail_rows):
    """h19 of D 50000's rerun from the tail's h17 state: its taken step (Delta moved), for the record."""
    recs = read_jsonl(os.path.join(raw, FIX, "release_ls.jsonl"))
    before = [r for r in tail_rows if r["harm"] == 17][0]["delta_after"]
    h19 = [r for r in recs if r["harm"] == 19 and r.get("accepted")]
    after = Decimal(h19[-1]["Delta"])
    return after - before


def main(argv):
    mutate = ""
    args = []
    for a in argv:
        if a.startswith("--mutate="):
            mutate = a.split("=", 1)[1]
        else:
            args.append(a)
    raw, out = args[0], args[1]
    cols = ["D", "harm", "steps", "outcome", "taken", "pending", "carried", "shift", "delta_before", "delta_after", "folders"]
    allrows = []
    for key, folders in CHAINS.items():
        if not os.path.exists(os.path.join(raw, folders[0], "rls.log")):
            continue
        rows = read_chain(raw, folders, mutate)
        allrows += rows
        if key == "50000":
            tail50 = rows
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for r in allrows:
            w.writerow([str(int(r["D"])) if c == "D" else ("+".join(r[c]) if c == "folders" else
                       (format(r[c], ".10e") if c in ("taken", "pending", "carried", "shift") else r[c])) for c in cols])
    print(f"{'D':>7} {'n':>3} {'st':>3} {'outcome':>9} {'taken':>13} {'pending':>13} {'carried':>13} {'shift':>13}")
    for r in allrows:
        print(f"{int(r['D']):>7} {r['harm']:>3} {r['steps']:>3} {r['outcome']:>9} {float(r['taken']):>13.5e} "
              f"{float(r['pending']):>13.5e} {float(r['carried']):>13.5e} {float(r['shift']):>13.5e}")
    if os.path.exists(os.path.join(raw, FIX, "release_ls.jsonl")):
        print(f"\nD 50000 rerun (I1146-mm5/h19fix2): h19's step, taken, moves Delta by {float(fix_row(raw, tail50)):.6e}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
