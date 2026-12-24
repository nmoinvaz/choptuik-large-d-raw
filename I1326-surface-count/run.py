#!/usr/bin/env python3
"""The driver of I1326-surface-count: run.py known|pilot|count|plant. Each command and its exit code go to logs/steps.log.
Stops itself (and writes STOP) when C: has less than 1.5 GB free."""
import glob
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
CODE = "C:/Users/nathan/Source/choptuik-1326hw/solver/inner_stokes"
D = OUT + "/count"
SEEDS = [f"--seed={OUT}/seed/full/{g}_grid.jsonl" for g in "crn"]
OPT = ["--M=3", "--h_lin=1e30", "--prec=128", "--num_tol=1e-22", "--num_n=20"]
PTS = ["--procs=6", "--cpu_limit=360"] + OPT
CSV = "data/gap_count_cells.csv"
sys.path.insert(0, CODE)
import third_zero as T  # noqa: E402


def now():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())


def note(text):
    with open(OUT + "/logs/steps.log", "a") as fh:
        fh.write(f"{now()} {text}\n")


def step(log, *args):
    cmd = [sys.executable, "-u"] + list(args)
    short = " ".join(a.replace(OUT, "$OUT") for a in args)
    note(f"start [{log}] {short}")
    with open(f"{OUT}/logs/{log}.log", "a") as fh:
        fh.write(f"--- {now()} {short}\n")
        fh.flush()
        p = subprocess.Popen(cmd, cwd=CODE, stdout=fh, stderr=subprocess.STDOUT)
        while p.poll() is None:
            if shutil.disk_usage("C:/").free < 1.5e9:
                subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
                note("STOP: C: below 1.5 GB")
                open(OUT + "/STOP", "w").close()
                sys.exit(9)
            time.sleep(5)
    note(f"rc {p.returncode} [{log}] {short}")
    return p.returncode


def records(grid):
    if not os.path.exists(grid):
        return []
    with open(grid) as fh:
        return [json.loads(line) for line in fh]


def state(grid):
    last = {(r["A"], r["w"]): r["status"] for r in records(grid)}
    return len(last), sum(s == "converged" for s in last.values()), sum(s == "no value" for s in last.values())


def points(log, gdir, lst, extra):
    grid = gdir + "/g_grid.jsonl"
    if gdir.endswith("/gap10"):      # area 10 is counted at radius 0.15 (radius.py)
        extra = extra + ["--rho=0.15", f"--seed={D}/radius12/g_grid.jsonl"]
    return step(log, "third_zero.py", "points", *SEEDS, f"--grid={grid}", f"--list={lst}", f"--out={grid}",
                f"--dir={gdir}/pts", *extra, *PTS)


def lines(path):
    if not os.path.exists(path):
        return []
    with open(path) as fh:
        return [x.strip() for x in fh if x.strip()]


def known():
    gdir = D + "/known"
    os.makedirs(gdir, exist_ok=True)
    scale = ["--sa=0.05", "--sw=0.025"]
    step("known", "gap_count.py", "list", "--gap=known", f"--out={gdir}/list.txt")
    points("known", gdir, gdir + "/list.txt", scale)
    points("known", gdir, gdir + "/list.txt", scale)
    for _ in range(8):
        step("known", "gap_count.py", "known", f"--dir={gdir}", f"--need={gdir}/need.txt")
        if not lines(gdir + "/need.txt"):
            break
        before = state(gdir + "/g_grid.jsonl")
        points("known", gdir, gdir + "/need.txt", scale)
        if state(gdir + "/g_grid.jsonl") == before:
            break
    start = next(r for r in records(gdir + "/g_grid.jsonl") if (float(r["A"]), float(r["w"])) == (3.75, 1.125))
    step("known", "third_zero.py", "locate", "--start=3.7706,1.1286", f"--from={start['file']}",
         f"--dir={gdir}/locate", *OPT)
    for mut in (None, "noplant", "nozero", "place"):
        step("known_checks", "gap_count.py", "known", f"--dir={gdir}", *([f"--mutate={mut}"] if mut else []))


def pilot():
    gdir = D + "/pilot"
    os.makedirs(gdir, exist_ok=True)
    with open(gdir + "/list.txt", "w") as fh:
        for w in (0.35, 0.75, 1.75, 2.35):
            for a in (4.25, 5.25):
                fh.write(f"{a},{w}\n")
    points("pilot", gdir, gdir + "/list.txt", ["--sa=0.1", "--sw=0.1"])


def valued(grid):
    if not os.path.exists(grid):
        return 0
    return len(T.read_points([grid], {})[1])


def march(log, gdir, lst):
    """the listed points, outward from the valued ones, until a pass adds no valued point (six passes at most)"""
    grid = gdir + "/g_grid.jsonl"
    for k in range(6):
        before = valued(grid)
        points(log, gdir, lst, ["--sa=0.1", "--sw=0.1", "--reach=1.5", "--stones=0.05"])
        note(f"{log}: pass {k}: points, converged, no value = {state(grid)}, valued {valued(grid)}")
        if valued(grid) == before:
            break


def area(n):
    gdir = f"{D}/gap{n}"
    os.makedirs(gdir, exist_ok=True)
    grid = gdir + "/g_grid.jsonl"
    step(f"gap{n}", "gap_count.py", "list", f"--gap={n}", f"--out={gdir}/list.txt")
    march(f"gap{n}", gdir, gdir + "/list.txt")
    for k in range(12):
        step(f"gap{n}_cells", "gap_count.py", "cells", f"--dir={D}", f"--need={D}")
        need = lines(f"{D}/need{n}.txt")
        done = {(float(r["A"]), float(r["w"])) for r in records(grid) if r["status"] == "no value"}
        todo = [x for x in need if tuple(float(v) for v in x.split(",")) not in done]
        note(f"gap{n} round {k}: {len(need)} midpoints asked, {len(todo)} to compute")
        if not todo:
            break
        before = valued(grid)
        march(f"gap{n}", gdir, f"{D}/need{n}.txt")
        if valued(grid) == before:
            break
    note(f"gap{n} done")


BOX = {5: (["--A=3.95,0.1,17", "--w=1.45,0.1,11"], "4.73,1.93"),
       10: (["--A=5.55,0.1,17", "--w=0.30,0.1,9"], "6.33,0.73")}


def plant(n):
    """one zero planted inside the area: third_zero.py cells must count it, and only it; noplant must fail"""
    gdir = f"{D}/gap{n}"
    box, at = BOX[n]
    args = ["third_zero.py", "cells", f"--grid={gdir}/g_grid.jsonl", *box, "--depth=4", f"--plant={at}", "--expect=1",
            f"--cells={gdir}/plant_cells.csv", f"--need={gdir}/plant_need.txt"]
    for _ in range(4):
        step(f"plant{n}", *args)
        if not lines(gdir + "/plant_need.txt"):
            break
        before = valued(gdir + "/g_grid.jsonl")
        march(f"plant{n}", gdir, gdir + "/plant_need.txt")
        if valued(gdir + "/g_grid.jsonl") == before:
            break
    step(f"plant{n}", *args, "--mutate=noplant")
    whole = ["gap_count.py", "plant", f"--dir={D}", f"--gap={n}", f"--at={at}", f"--need={gdir}/plant_need.txt"]
    for _ in range(6):
        step(f"plant{n}", *whole)
        if not lines(gdir + "/plant_need.txt"):
            break
        before = valued(gdir + "/g_grid.jsonl")
        march(f"plant{n}", gdir, gdir + "/plant_need.txt")
        if valued(gdir + "/g_grid.jsonl") == before:
            break
    step(f"plant{n}", *whole, "--mutate=noplant")
    step(f"plant{n}", *whole, "--mutate=corners")


def radius():
    """area 10's two top rows at radius 0.12, then the points above A 6 again at 0.15 and 0.10"""
    gdir = D + "/radius12"
    os.makedirs(gdir, exist_ok=True)
    rows = [(round(5.55 + 0.1 * i, 2), w) for i in range(17) for w in (1.0, 1.1)]
    with open(gdir + "/rows.txt", "w") as fh:
        fh.writelines(f"{a},{w}\n" for a, w in rows)
    march("radius", gdir, gdir + "/rows.txt")
    own = f"--seed={gdir}/g_grid.jsonl"
    for rho in ("0.15", "0.10"):
        rdir = f"{D}/radius{rho[2:]}"
        os.makedirs(rdir, exist_ok=True)
        with open(rdir + "/list.txt", "w") as fh:
            fh.writelines(f"{a},{w}\n" for a, w in rows if a > 6)
        step("radius", "third_zero.py", "points", own, f"--grid={rdir}/g_grid.jsonl", f"--list={rdir}/list.txt",
             f"--out={rdir}/g_grid.jsonl", f"--dir={rdir}/pts", "--sa=0.1", "--sw=0.1", f"--rho={rho}", *PTS)


def noise():
    """gap_count.py noise's points of areas 5 and 10 re-tuned at 192 bits, and one radius-0.12 point above A = 6"""
    p = subprocess.run([sys.executable, "gap_count.py", "noise", f"--dir={D}", "--list"], cwd=CODE,
                       capture_output=True, text=True, check=True)
    jobs = []
    for line in p.stdout.splitlines():
        x = line.split()
        if len(x) == 4 and x[0] in ("5", "10"):
            jobs.append((f"{D}/gap{x[0]}/noise", x[1], x[2], x[3], "0.15" if x[0] == "10" else "0.12"))
    jobs.append((f"{D}/radius12/noise", "6.15", "1.1",
                 next(r["file"] for r in records(f"{D}/radius12/g_grid.jsonl")
                      if (float(r["A"]), float(r["w"])) == (6.15, 1.1) and r["status"] == "converged"), "0.12"))

    def one(job):
        nd, a, w, rec, rho = job
        os.makedirs(nd, exist_ok=True)
        return step("noise", "third_zero.py", "tune", f"--A={a}", f"--w={w}", f"--from={rec}", f"--out={nd}/p{a}_{w}.json",
                    f"--log={nd}/p{a}_{w}.log", f"--rho={rho}", "--M=3", "--h_lin=1e30", "--prec=192", "--num_tol=1e-30",
                    "--num_n=30", "--cpu_limit=2400")

    note(f"noise: {len(jobs)} points")
    with ThreadPoolExecutor(6) as pool:
        list(pool.map(one, jobs))
    step("noise_checks", "gap_count.py", "noise", f"--dir={D}")
    step("noise_checks", "gap_count.py", "noise", f"--dir={D}", "--mutate=noise")


def count():
    area(5)
    open(OUT + "/done_area5", "w").close()
    area(6)
    step("cells", "gap_count.py", "cells", f"--dir={D}", f"--csv={CSV}")
    step("cells", "gap_count.py", "cells", f"--dir={D}", "--mutate=sheet")


if __name__ == "__main__":
    os.makedirs(OUT + "/logs", exist_ok=True)
    note(f"phase {sys.argv[1]} begins, pid {os.getpid()}")
    {"known": known, "pilot": pilot, "count": count, "radius": radius, "area10": lambda: area(10),
     "plant5": lambda: plant(5), "plant10": lambda: plant(10), "noise": noise}[sys.argv[1]]()
    note(f"phase {sys.argv[1]} done")
    open(f"{OUT}/done_{sys.argv[1]}", "w").close()
