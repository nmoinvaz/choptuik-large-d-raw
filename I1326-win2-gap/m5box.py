# the winding of r1 at M = 5 over a small box. usage: m5box.py list|seed|need|count 1|2 [--mutate=plant]
#  box 1: around the fifth zero dh370 located at M = 5, which the count must return (known truth)
#  box 2: around the M = 3 zero of gap 2, wide enough for a move of 0.1 in A and in w, not holding box 1's zero
# seed: dh370's M = 5 records (raw I1326-dh370/ladder/grid2) and this run's own, without any point about to be tuned
import json, math, os, sys
sys.path.insert(0, "D:/choptuik-gapcount/solver/inner_stokes")
import gap_count as G

OUT = "D:/choptuik-gapcount-out"
REF = OUT + "/ref/dh370/I1326-dh370/ladder/grid2/grid2.jsonl"
BOX = {"1": ((5.43, 0.03, 3), (1.335, 0.03, 3)), "2": ((5.57, 0.06, 5), (1.53, 0.06, 5))}
KNOWN = (5.455002685, 1.362650708)                  # dh370, branch wip/i1326-ladder, 5312e069
mode, n = sys.argv[1], sys.argv[2]
D, box = f"{OUT}/m5box{n}", BOX[n]
grid = D + "/g_grid.jsonl"


def key_of(r):
    return (G.r9(float(r["A"])), G.r9(float(r["w"])))


if mode == "list":
    with open(D + "/list.txt", "w") as fh:
        fh.writelines(f"{a},{w}\n" for a, w in G.base_points(box))
elif mode == "seed":
    want = {tuple(G.r9(float(x)) for x in line.split(",")) for line in open(D + "/list.txt") if line.strip()}
    out = []
    for g in [REF] + [f"{OUT}/m5box{m}/g_grid.jsonl" for m in BOX] + [OUT + "/m5box2_r012/g_grid.jsonl", OUT + "/gap2/follow/m5seed.jsonl"]:
        if os.path.exists(g):
            for line in open(g):
                r = json.loads(line)
                r["file"] = G.T.local_record(r["file"], g).replace("\\", "/")
                if key_of(r) not in want:
                    out.append(json.dumps(r) + "\n")
    with open(D + "/seed.jsonl", "w") as fh:
        fh.writelines(out)
    print(f"{len(out)} seed lines")
else:
    key, val, why = G.read(grid)
    leaves, need, whole = G.count(val, box, why)
    if mode == "need":
        done = set(key)
        with open(D + "/list.txt", "w") as fh:
            fh.writelines(f"{a},{w}\n" for a, w in sorted(need) if (a, w) not in done)
        sys.exit(0)
    plant = "--mutate=plant" in sys.argv
    if plant:
        val = G.planted(val, (KNOWN[0] + 0.01, KNOWN[1] - 0.01) if n == "1" else (5.69, 1.66))
        leaves, need, whole = G.count(val, box, why)
    t = G.tuned(key, val)
    res = [G.edge_resid(t[p[i]], t[p[(i + 1) % len(p)]], p[i], p[(i + 1) % len(p)])
           for p in (x[7] for x in leaves) for i in range(len(p))]
    print(f"box {n}: A {box[0][0]}-{G.r9(box[0][0] + box[0][1] * (box[0][2] - 1))}, w {box[1][0]}-"
          f"{G.r9(box[1][0] + box[1][1] * (box[1][2] - 1))}; {len(key)} points, {len(val)} valued")
    for a0, a1, w0, w1, lev, wd, s, pts, cl, reason in leaves:
        if cl != "CLEAR":
            print(f"   {cl} A {a0}-{a1}, w {w0}-{w1}: winding {wd}, largest step "
                  f"{'-' if s is None else round(s, 1)} deg {reason}")
    wsum = sum(x[5] or 0 for x in leaves)
    bad = sum(x[8] in ("REFINE", "INCOMPLETE") for x in leaves)
    print(f"{len(leaves)} leaves, {bad} not resolved, leaf windings add to {wsum}, boundary winds {whole}; "
          f"sheet test on {len(res)} steps, largest residual {max(res):.2e} (bar {G.SHEET:g})" if res else
          f"{len(leaves)} leaves, {bad} not resolved, no counted cell")
    good = bool(res) and max(res) <= G.SHEET and not bad and whole == wsum
    if n == "1":
        zc = [x for x in leaves if x[8] == "ZERO"]
        good = good and whole == 1 and len(zc) == 1 and zc[0][5] == 1 and G.holds(zc[0], KNOWN)
    else:
        good = good and whole == 0 and not any(x[8] == "ZERO" for x in leaves)
    print(f"BOX {n} {'PASS' if good else 'FAIL'} (expected: {'one zero, the known one' if n == '1' else 'no zero'})"
          + (" [mutated: plant]" if plant else ""))
    sys.exit(0 if good else 1)
