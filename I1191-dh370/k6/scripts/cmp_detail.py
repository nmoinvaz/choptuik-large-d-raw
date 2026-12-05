import json, sys, re, collections
sys.argv = [sys.argv[0]] + sys.argv[1:]
exec(open("cmp_stage.py").read().split("for st in STAGES:")[0])
st = sys.argv[4]
d = f"{run}/k{K}/data_{st}" if not st.startswith("/") else st
nr = recs(f"{d}/planted_results_k{K}.jsonl")
ro = []
for n in sorted(set(sr) | set(nr)):
    if n not in sr or n not in nr: ro.append((n, "added" if n in nr else "gone", None, None)); continue
    walk(sr[n], nr[n], [n], ro)
by = collections.defaultdict(list)
for r in ro:
    p = r[0].split("/")
    if p[-1] == "seconds" or "seconds" in p[-1]: continue
    by[p[0]].append(r)
for n, rs in by.items():
    fin = [r for r in rs if r[3] is not None]
    mx = max(fin, key=lambda r: r[3]) if fin else None
    print(f"{n:40s} {len(rs):3d} fields; max rel {mx[3] if mx else 0:.2e} at {'/'.join(mx[0].split('/')[1:]) if mx else '-'}; non-numeric {[r[0] for r in rs if r[3] is None][:3]}")
