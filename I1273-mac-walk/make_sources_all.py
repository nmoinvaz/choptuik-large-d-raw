"""sources.csv for lowD_endgame.py table: every state of the previous table (prev.csv, 117 rows) and, at each of its D,
the state the Delta table cites (hp/data/delta_tilted_lowD.csv's best row, else delta_dd_lowD.csv's: its state found
by M and the exact Delta_hi and Delta_lo in the folder of its record), each with its record: the solve's json beside a
raw npz, else the points jsonl the Delta table names for that state. Also writes cited.txt, the paths in the raw-data
repository of the cited states the previous table did not read. Prints the D whose cited state is not stored, and every state without a record.

    python3 make_sources_all.py MAIN_CHECKOUT RAW_CLONE RAW_COMMIT prev.csv > sources.csv
"""
import csv, glob, json, os, re, sys
import numpy as np
main, raw, commit, prev = sys.argv[1:5]
here = os.path.dirname(os.path.abspath(__file__))
tl = list(csv.DictReader(open(os.path.join(main, "hp/data/delta_tilted_lowD.csv"))))
dd = list(csv.DictReader(open(os.path.join(main, "hp/data/delta_dd_lowD.csv"))))
out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(["file", "source", "record"])
seen, cited = set(), []


def delta(path):
    z = np.load(path, allow_pickle=True)
    return repr(float(z["zh"][-1])), repr(float(z["zl"][-1])), json.loads(str(z["meta"]))


def dd_record(D, M, hi, lo, home):
    """the points jsonl of delta_dd_lowD.csv's row at D, M with this Delta_hi, Delta_lo, as 'raw ...' or 'main ...',
    only from the state's own folder (home: its raw task folder, or 'data' for main's states): another run's state at
    the same Delta, such as T82-win's M 384 that #1014's B1 took one Newton step from, is not this state's record"""
    # by Delta_hi + Delta_lo, as lowD_endgame.py's record check reads it: main's states keep a lo part a few ulps
    # from their row's
    m = [x for x in dd if float(x["D"]) == D and int(x["M"]) == M
         and float(x["Delta_hi"]) + float(x["Delta_lo"]) == float(hi) + float(lo)]
    m = sorted([x for x in m if x["source"].split("/")[0] == home], key=lambda x: x["best"] != "1")
    if not m:
        return ""
    s = m[0]["source"]
    return f"main hp/{s}" if s.startswith("data/") else f"raw {s}"


def row(where, path, source=None):
    """where: 'raw' (path in the raw clone) or 'main' (path in the checkout); source: the previous table's citation"""
    name = os.path.basename(path)
    if name in seen:
        return
    seen.add(name)
    full = os.path.join(raw if where == "raw" else main, path)
    hi, lo, meta = delta(full)
    j = full[:-4] + ".json"
    if where == "raw" and os.path.exists(j):
        rec = f"raw {path[:-4]}.json"
    else:
        rec = dd_record(meta["D"], meta["M"], hi, lo, path.split("/")[0] if where == "raw" else "data")
    if not rec:
        print(f"no record: {where} {path}", file=sys.stderr)
    out.writerow([name, source or (f"raw {path} at {commit}" if where == "raw" else f"main {path}"), rec])


old = list(csv.DictReader(open(prev)))
for r in old:
    s = r["source"].split()
    row(s[0], s[1], r["source"])
for r in old:
    D = float(r["D"])
    t = [x for x in tl if float(x["D"]) == D and x["best"] == "1"]
    b = [x for x in dd if float(x["D"]) == D and x["best"] == "1"]
    if t:
        path = t[0]["source"][:-5] + ".npz"
        where = "raw"
    elif b:
        hi, lo, M = repr(float(b[0]["Delta_hi"])), repr(float(b[0]["Delta_lo"])), int(b[0]["M"])
        if b[0]["source"].startswith("data/"):
            where, pool = "main", sorted(glob.glob(os.path.join(main, "hp/data/lowD_states", f"*_M{M}*.npz")))
        else:
            where = "raw"
            pool = sorted(glob.glob(os.path.join(raw, b[0]["source"].split("/")[0], "states", f"*_M{M}*.npz")))
        pool = [p for p in pool if not re.search(r"ckpt|fail|plan|MUT|_p1_", os.path.basename(p))]
        hits = [p for p in pool if delta(p)[:2] == (hi, lo) and delta(p)[2]["D"] == D]
        if len(hits) != 1:
            print(f"D {r['D']}: cited M {M} of {b[0]['source']}: {len(hits)} stored states match", file=sys.stderr)
            continue
        path = os.path.relpath(hits[0], raw if where == "raw" else main)
    else:
        print(f"D {r['D']}: the Delta tables cite no state", file=sys.stderr)
        continue
    if os.path.basename(path) not in seen:
        if where != "raw":
            sys.exit(f"D {r['D']}: the cited state {path} is not in the raw-data repository")
        cited.append(path)
    row(where, path)
open(os.path.join(here, "cited.txt"), "w").write("".join(p + "\n" for p in cited))
print(f"{len(seen)} states, {len(cited)} cited states not in {prev}", file=sys.stderr)
