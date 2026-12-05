"""cmp_ds.py K RUN STORED_DIR: the ds chain's final checks and records (RUN/dsK/data) against the stored files: per checks key the leaves that differ
and the largest relative change; the record fields that differ besides seconds, and the records whose estimator flips between a number and None."""
import json, collections, sys
K, run, sd = sys.argv[1:4]
sys.argv = ["x", K, run, sd]
exec(open("cmp_stage.py").read().split("for st in STAGES:")[0])
d = f"{run}/ds{K}/data"
nc = json.load(open(f"{d}/planted_checks_k{K}.json"))
out = []; walk(sc, nc, [], out)
by = collections.defaultdict(list)
for r in out: by[r[0].split("/")[0]].append(r)
for k, rs in by.items():
    fin = [r for r in rs if r[3] is not None]
    mx = max(fin, key=lambda r: r[3]) if fin else None
    print(f"{k:45s} {len(rs):4d} leaves; max rel {mx[3]:.2e} at {'/'.join(mx[0].split('/')[1:])[:70]} ({mx[1]:.6g} -> {mx[2]:.6g})" if mx else f"{k:45s} {len(rs)} leaves")
    for r in rs:
        if r[3] is None: print("    nonnumeric", str(r)[:200])
nr = recs(f"{d}/planted_results_k{K}.jsonl"); ro = []
for n in sorted(set(sr) | set(nr)):
    if n not in sr or n not in nr: ro.append((n, "added/gone", None, None)); continue
    walk(sr[n], nr[n], [n], ro)
ro = [r for r in ro if not r[0].endswith("seconds")]
fin = [r for r in ro if r[3] is not None]
print(len(ro), "record fields differ besides seconds; max rel", max(r[3] for r in fin))
print("records differ:", len({r[0].split('/')[0] for r in ro}), "of", len(nr))
fl = [r for r in ro if r[3] is None]
by = collections.defaultdict(list)
for r in fl: by[r[0].split("/")[0]].append(r)
for n, rs in by.items():
    print(f"  number/None flips in {n}: {len(rs)}", dict(collections.Counter((type(r[1]).__name__, type(r[2]).__name__) for r in rs)))
