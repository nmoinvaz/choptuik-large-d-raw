"""cmp_stage.py K RUN STORED_DIR: for each stage dir RUN/kK/data_STAGE, the leaves of the checks file and the fields of the records that
differ from the stored files in STORED_DIR, with the relative change. Prints the largest per stage and key."""
import json, sys, os, math
K, run, sd = sys.argv[1], sys.argv[2], sys.argv[3]
STAGES = "converge plants plants-check real ring calib recomplete project combine table".split()
sc = json.load(open(f"{sd}/planted_checks_k{K}.json"))
def recs(p):
    return {json.loads(l)["name"]: json.loads(l) for l in open(p) if l.strip()}
sr = recs(f"{sd}/planted_results_k{K}.jsonl")
rows = []
def walk(a, b, path, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for x in sorted(set(a) | set(b)):
            if x not in a or x not in b: out.append(("/".join(path + [x]), "missing", None, None)); continue
            walk(a[x], b[x], path + [x], out)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b): out.append(("/".join(path), "len", len(a), len(b))); return
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, path + [str(i)], out)
    elif a != b:
        if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
            rel = abs(b - a) / abs(a) if a else (0.0 if b == a else float("inf"))
            out.append(("/".join(path), a, b, rel))
        else:
            out.append(("/".join(path), a, b, None))
for st in STAGES:
    d = f"{run}/k{K}/data_{st}"
    if not os.path.isdir(d): print(st, "no data"); continue
    nc = json.load(open(f"{d}/planted_checks_k{K}.json"))
    out = []
    walk(sc, nc, [], out)
    nr = recs(f"{d}/planted_results_k{K}.jsonl")
    ro = []
    for n in sorted(set(sr) | set(nr)):
        if n not in sr or n not in nr: ro.append((n, "added" if n in nr else "gone", None, None)); continue
        walk(sr[n], nr[n], [n], ro)
    fin = [r for r in out if r[3] is not None]
    mx = max(fin, key=lambda r: r[3]) if fin else None
    rmx = [r for r in ro if r[3] is not None]
    rm = max(rmx, key=lambda r: r[3]) if rmx else None
    print(f"{st:11s} checks: {len(out):3d} leaves differ, max rel {mx[3] if mx else 0:.2e} at {mx[0] if mx else '-'} | records: {len(ro):4d} fields differ, max rel {rm[3] if rm else 0:.2e} at {rm[0] if rm else '-'}")
    for r in out + ro:
        if r[3] is None: print("   non-numeric/structure:", r)
