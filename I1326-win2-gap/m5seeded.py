#!/usr/bin/env python3
"""Box 2 at M = 5 and xi1 0.10 (gap_count_m5.py): tune every point the count asks for, the outer ring first, each from
this run's own tune of the same point at xi1 0.12 where there is one, else from the nearest valued point. Appends to
m5box2/g_grid.jsonl in third_zero.py points' record form; the number of processes is read from procs2."""
import json
import os
import subprocess
import sys
import time

SRC = "D:/choptuik-gapcount/solver/inner_stokes"
OUT = "D:/choptuik-gapcount-out"
sys.path.insert(0, SRC)
import gap_count as G  # noqa: E402
import gap_count_m5 as M  # noqa: E402

D = OUT + "/m5box2"
ARGS = ["--M=5", "--rho=0.10", "--prec=128", "--num_tol=1e-24", "--num_n=18"]
BOX = M.BOX["2"]
(A0, DA, NA), (W0, DW, NW) = BOX


def ring(k):
    return (k[0] in (G.r9(A0), G.r9(A0 + (NA - 1) * DA)) and G.r9(W0) <= k[1] <= G.r9(W0 + (NW - 1) * DW)) or \
        (k[1] in (G.r9(W0), G.r9(W0 + (NW - 1) * DW)) and G.r9(A0) <= k[0] <= G.r9(A0 + (NA - 1) * DA))


def procs():
    try:
        with open(OUT + "/procs2") as fh:
            return max(1, int(fh.read()))
    except (OSError, ValueError):
        return 1


def far(q, k):
    return ((q[0] - k[0]) / 0.1) ** 2 + ((q[1] - k[1]) / 0.05) ** 2


def main():
    os.makedirs(D + "/pts", exist_ok=True)
    grid = D + "/g_grid.jsonl"
    open(grid, "a").close()
    okey, oval, _ = G.read(OUT + "/m5box2_r012/g_grid.jsonl")
    running, tried, n = {}, {}, 0
    while True:
        key, val, why = G.read(grid)
        want = {k for k in G.base_points(BOX) if k not in val}
        for v in (val, M.planted(val, "2")):
            want |= {k for k in G.count(v, BOX, why)[1] if k not in val}
        pend = sorted((k for k in want if k not in running and len(tried.get(k, ())) < 2),
                      key=lambda k: (not ring(k), k[1], k[0]))
        if not pend and not running:
            break
        while pend and len(running) < procs():
            k = pend.pop(0)
            src = {q: okey[q]["file"] for q in oval}
            src.update({q: key[q]["file"] for q in val})
            cand = [q for q in src if q not in tried.get(k, ())]
            q = k if k in oval and k not in tried.get(k, ()) else min(cand, key=lambda q: far(q, k))
            start = okey[k]["file"] if q == k else src[q]
            tried.setdefault(k, set()).add(q)
            n += 1
            f = f"{D}/pts/p{k[0]:.6f}_{k[1]:.6f}_s{len(tried[k])}.json"
            cmd = [sys.executable, "-u", SRC + "/third_zero.py", "tune", f"--A={k[0]!r}", f"--w={k[1]!r}",
                   f"--from={start}", f"--out={f}", f"--log={f[:-5]}.log"] + ARGS
            fh = open(f[:-5] + ".stdout", "w")
            running[k] = (subprocess.Popen(cmd, stdout=fh, stderr=subprocess.STDOUT, cwd=SRC,
                                           creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS),
                          fh, q, time.time(), f, n)
        done = [k for k, v in running.items() if v[0].poll() is not None]
        if not done:
            time.sleep(3)
            continue
        for k in done:
            pr, fh, q, ts, f, i = running.pop(k)
            fh.close()
            try:
                with open(f) as fr:
                    d = json.load(fr)
            except (OSError, ValueError):
                d = {"status": "no record"}
            rec = {"i": f"s{i}", "j": 0, "A": repr(k[0]), "w": repr(k[1]), "status": d.get("status"),
                   "from": f"{q[0]},{q[1]}", "file": f, "evals": d.get("evals"), "sec": round(time.time() - ts, 1),
                   "r1": d.get("r1"), "H_step": d.get("H_step"), "rc": pr.returncode}
            with open(grid, "a") as fo:
                fo.write(json.dumps(rec) + "\n")
            left = sum(1 for p in G.base_points(BOX) if ring(p) and p not in G.read(grid)[1])
            print(f"{time.strftime('%H:%M:%S', time.gmtime())} {k} from {q}: {rec['status']} evals {rec['evals']} "
                  f"{rec['sec']} s; ring points left {left}", flush=True)
    print(f"== done box 2 {time.strftime('%H:%M:%S', time.gmtime())}", flush=True)


if __name__ == "__main__":
    main()
