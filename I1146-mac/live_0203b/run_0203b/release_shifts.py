"""Per-harmonic Delta shifts of hp's p1 harmonic releases (form_s.py release_ls), from release_ls.jsonl and rls.log (#1146).

A release of harmonic n takes outer steps (records with "accepted"; each carries the Delta after it) and ends with a record
that is not taken: "done": true (released) or "ddelta_floor" (a Delta floor, not released). That record's dDelta_full is
the pending step's Delta part, never applied. Since release n + 2 starts from the same state, its first pending step
includes n's untaken pending. Columns:
  taken    = Delta after n's last accepted step - Delta before n (exact, from the 40-digit Delta strings);
  pending  = the final record's dDelta_full (the untaken step), 0 for a stage still running;
  carried  = the previous harmonic's untaken pending in the same chain (0 at a chain's start);
  shift    = taken + pending - carried: n's own first-order Delta shift, the sum of which over a chain is the Delta change
             if every pending step were taken.
A chain is a list of folders that continue one another (a stage resumed from a step state); the carried pending runs
through it. Usage:
    python3 release_shifts.py ROOT OUT.csv CHAIN [CHAIN ...]
  CHAIN = D:M:folder1+folder2+...   (folders relative to ROOT, each with release_ls.jsonl and rls.log)
  --mutate=drop_last: drop each chain's last record (a control; the last harmonic's row must change).
"""
import csv
import json
import os
import re
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60


def read_chain(root, D, M, folders, mutate=""):
    rows = []
    carried = Decimal(0)
    recs_all = []
    for f in folders:
        recs = []
        with open(os.path.join(root, f, "release_ls.jsonl")) as fh:
            for line in fh:
                line = line.strip()
                if line:
                    recs.append(json.loads(line.replace("NaN", "null")))
        recs_all.append((f, recs))
    if mutate == "drop_last":
        f, recs = recs_all[-1]
        recs_all[-1] = (f, recs[:-1])
    cur = {}
    order = []
    delta = None
    for f, recs in recs_all:
        p = os.path.join(root, f)
        with open(os.path.join(p, "rls.log")) as fh:
            for line in fh:
                m = re.match(r"release_ls from (\S+): D (\S+), Delta (\S+),", line)
                if m:
                    if delta is None:
                        delta = Decimal(m.group(3))
                    break
        for r in recs:
            k = r["harm"]
            if k not in cur:
                cur[k] = dict(D=D, M=M, harm=k, folders=f, steps=0, delta_before=delta, delta_after=delta,
                              F_end=None, outcome="running", pending=Decimal(0), carried=carried, first_dd=r["dDelta_full"],
                              last_dh=None)
                order.append(k)
            elif f not in cur[k]["folders"].split("+"):
                cur[k]["folders"] += "+" + f
            row = cur[k]
            row["last_dh"] = r["dh"]
            if r.get("accepted"):
                row["steps"] += 1
                delta = Decimal(r["Delta"])
                row["delta_after"] = delta
                row["F_end"] = r.get("F_new")
            elif r.get("done") is True:
                row["outcome"] = "released"
                row["pending"] = Decimal(repr(r["dDelta_full"]))
                row["F_end"] = r["F"]
                carried = row["pending"]
            elif "ddelta_floor" in r:
                row["outcome"] = "floor"
                row["pending"] = Decimal(repr(r["dDelta_full"]))
                row["F_end"] = r["F"]
                carried = row["pending"]
            else:
                # a rejected or unaccepted step (no Delta): the stage stopped there
                row["outcome"] = "stopped"
                row["F_end"] = r.get("F")
    for k in order:
        row = cur[k]
        row["taken"] = row["delta_after"] - row["delta_before"]
        row["shift"] = row["taken"] + row["pending"] - row["carried"]
        rows.append(row)
    return rows


def main(argv):
    mutate = ""
    args = []
    for a in argv:
        if a.startswith("--mutate="):
            mutate = a.split("=", 1)[1]
        else:
            args.append(a)
    root, out = args[0], args[1]
    rows = []
    for ch in args[2:]:
        D, M, fs = ch.split(":", 2)
        rows += read_chain(root, D, int(M), fs.split("+"), mutate)
    cols = ["D", "M", "harm", "steps", "outcome", "taken", "pending", "carried", "shift", "first_dd", "F_end", "last_dh",
            "delta_before", "delta_after", "folders"]
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for r in rows:
            w.writerow([f"{float(r[c]):.6e}" if c in ("taken", "pending", "carried", "shift") else
                        (f"{r[c]:.6e}" if isinstance(r[c], float) else r[c]) for c in cols])
    print(f"{'D':>7} {'M':>3} {'n':>3} {'st':>3} {'outcome':>9} {'taken':>12} {'pending':>12} {'shift':>12} {'F_end':>9}")
    for r in rows:
        print(f"{r['D']:>7} {r['M']:>3} {r['harm']:>3} {r['steps']:>3} {r['outcome']:>9} {float(r['taken']):>12.4e} "
              f"{float(r['pending']):>12.4e} {float(r['shift']):>12.4e} {r['F_end'] if r['F_end'] is None else format(r['F_end'], '.2e'):>9}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
