#!/usr/bin/env python3
"""The driver of I1326-surface-count: run.py known|pilot|count|plant. Each command and its exit code go to logs/steps.log.
Stops itself (and writes STOP) when C: has less than 0.8 GB free."""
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
            if shutil.disk_usage("C:/").free < 0.8 * 1024**3:
                subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
                note("STOP: C: below 0.8 GB")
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


def left_open(a, w):
    """area 10's part where the tune fails (t5): no more tries below w = 0.4 from A = 5.65"""
    return a >= 5.65 - 1e-9 and w < 0.4 - 1e-9


def march(log, gdir, lst, passes=6, stones=True):
    """the listed points, outward from the valued ones, until a pass adds no valued point. Without stones a point has
    two tries a pass, from its nearest valued neighbors, and no halved steps"""
    grid = gdir + "/g_grid.jsonl"
    if gdir.endswith("/gap10"):      # halved steps do not end below w = 0.45 (finish10)
        passes, stones = 2, False
        kept = [x for x in lines(lst) if not left_open(*(float(v) for v in x.split(",")))]
        lst = gdir + "/march.txt"
        with open(lst, "w") as fh:
            fh.writelines(x + "\n" for x in kept)
    for k in range(passes):
        before = valued(grid)
        points(log, gdir, lst, ["--sa=0.1", "--sw=0.1", "--reach=1.5"] + (["--stones=0.05"] if stones else []))
        note(f"{log}: pass {k}: points, converged, no value = {state(grid)}, valued {valued(grid)}")
        if valued(grid) == before:
            break


def finish10():
    """area 10 after its first pass was stopped at 12:09 UTC: the base points left, then the midpoints the cells ask
    for, without halved steps; no new round starts after 13:20 UTC"""
    gdir = D + "/gap10"
    grid = gdir + "/g_grid.jsonl"
    march("gap10", gdir, gdir + "/list.txt")
    for k in range(12):
        step("gap10_cells", "gap_count.py", "cells", f"--dir={D}", f"--need={D}")
        need = lines(f"{D}/need10.txt")
        done = {(float(r["A"]), float(r["w"])) for r in records(grid) if r["status"] == "no value"}
        asked = {(float(r["A"]), float(r["w"])) for r in records(grid)}
        todo = [x for x in need if tuple(float(v) for v in x.split(",")) not in done | asked]
        note(f"gap10 round {k}: {len(need)} midpoints asked, {len(todo)} not tried yet")
        if not todo or time.strftime("%H:%M", time.gmtime()) > "13:20":
            break
        with open(f"{gdir}/round.txt", "w") as fh:
            fh.writelines(x + "\n" for x in todo)
        march("gap10", gdir, gdir + "/round.txt")
    note("gap10 done")


def flips():
    """the midpoints of area 10's cells that wind with a phase step near 180 deg, on 3 processes"""
    gdir = D + "/gap10"
    grid = gdir + "/g_grid.jsonl"
    step("flips", "third_zero.py", "points", *SEEDS, f"--seed={D}/radius12/g_grid.jsonl", f"--grid={grid}",
         f"--list={gdir}/flips.txt", f"--out={grid}", f"--dir={gdir}/pts", "--sa=0.1", "--sw=0.1", "--reach=1.5",
         "--rho=0.15", "--procs=3", "--cpu_limit=360", *OPT)


def locate10():
    """Newton on r1 from the one place where r1's part across the line of its phases changes sign too"""
    gdir = D + "/gap10"
    rec = [r for r in records(gdir + "/g_grid.jsonl")
           if (float(r["A"]), float(r["w"])) == (7.0, 0.5) and r["status"] == "converged"][-1]
    step("locate10", "third_zero.py", "locate", "--start=7.02,0.5", f"--from={rec['file']}", f"--dir={gdir}/zero_a",
         "--rho=0.15", "--iters=8", *OPT)


ZERO_A = ("7.012253155", "0.502467316")        # located at radius 0.15 by locate10


def repeat12():
    """the zero again at radius 0.12, from the 0.15 record"""
    gdir = D + "/gap10"
    step("locate10", "third_zero.py", "locate", f"--start={ZERO_A[0]},{ZERO_A[1]}", f"--from={gdir}/zero_a/e8.json",
         f"--dir={gdir}/zero_a12", "--rho=0.12", "--iters=8", *OPT)


def check10():
    """the zero at 192 bits, order 30, tolerance 1e-30; and one tune there at radius 0.10 with 25 minutes of CPU"""
    gdir = D + "/gap10"
    a, w = ZERO_A
    out = f"{gdir}/zero_a/b192"
    step("check10", "third_zero.py", "tune", f"--A={a}", f"--w={w}", f"--from={gdir}/zero_a/e8.json",
         f"--out={out}.json", f"--log={out}.log", "--rho=0.15", "--M=3", "--h_lin=1e30", "--prec=192",
         "--num_tol=1e-30", "--num_n=30", "--cpu_limit=1800")


def radius10_zero():
    gdir = D + "/gap10"
    a, w = ZERO_A
    out = f"{gdir}/zero_a/r10"
    step("check10", "third_zero.py", "tune", f"--A={a}", f"--w={w}", f"--from={gdir}/zero_a/e8.json",
         f"--out={out}.json", f"--log={out}.log", "--rho=0.10", "--cpu_limit=1500", *OPT)


def locate_b(rho="0.15", tag="zero_b", start="6.278,0.4744", frm=None):
    gdir = D + "/gap10"
    if frm is None:
        frm = [r for r in records(gdir + "/edge.jsonl") + records(gdir + "/g_grid.jsonl")
               if (float(r["A"]), float(r["w"])) == (6.275, 0.475) and r["status"] == "converged"][-1]["file"]
    step("locate_b", "third_zero.py", "locate", f"--start={start}", f"--from={frm}", f"--dir={gdir}/{tag}",
         f"--rho={rho}", "--iters=8", *OPT)


def repeat_b():
    """the second zero at radius 0.12 (locate), 0.10 (one tune) and at 192 bits (one tune), side by side"""
    gdir = D + "/gap10"
    with open(gdir + "/zero_b/locate.jsonl") as fh:
        z = [json.loads(line) for line in fh][-1]
    a, w, frm = f"{z['A']:.9f}", f"{z['w']:.9f}", z["file"]

    def tune(tag, *args):
        out = f"{gdir}/zero_b/{tag}"
        step("repeat_b", "third_zero.py", "tune", f"--A={a}", f"--w={w}", f"--from={frm}", f"--out={out}.json",
             f"--log={out}.log", *args)

    jobs = [lambda: locate_b("0.12", "zero_b12", f"{a},{w}", frm),
            lambda: tune("r10", "--rho=0.10", "--cpu_limit=700", *OPT),
            lambda: tune("b192", "--rho=0.15", "--M=3", "--h_lin=1e30", "--prec=192", "--num_tol=1e-30", "--num_n=30",
                         "--cpu_limit=700")]
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda j: j(), jobs))


def last_round(until="16:45"):
    """one more round of area 10's midpoints, the REFINE cells with the smallest phase step first, the open part left
    out; stopped at `until` UTC. procs_file holds the number of processes"""
    import gap_count as G
    gdir = D + "/gap10"
    grid = gdir + "/g_grid.jsonl"
    key, val, why = G.read(grid)
    leaves, need, _ = G.count(val, G.GAPS["10"], why)
    tried = {(float(r["A"]), float(r["w"])) for r in records(grid)}
    order = []
    for a0, a1, w0, w1, lev, wd, big, pts, cl, reason in sorted((x for x in leaves if x[8] == "REFINE"),
                                                                 key=lambda x: (x[6], -x[2])):
        am, wm = (a0 + a1) / 2, (w0 + w1) / 2
        for k in ((am, wm), (am, w0), (a1, wm), (am, w1), (a0, wm)):
            k = (round(k[0], 9), round(k[1], 9))
            if k in need and k not in val and k not in tried and k not in order and not left_open(*k):
                order.append(k)
    with open(gdir + "/last.txt", "w") as fh:
        fh.writelines(f"{a},{w}\n" for a, w in order)
    note(f"last round: {len(order)} midpoints, smallest step first, until {until} UTC")
    cmd = [sys.executable, "-u", "third_zero.py", "points", *SEEDS, f"--seed={D}/radius12/g_grid.jsonl",
           f"--grid={grid}", f"--list={gdir}/last.txt", f"--out={grid}", f"--dir={gdir}/pts", "--sa=0.1", "--sw=0.1",
           "--reach=1.5", "--rho=0.15", "--ordered", f"--procs_file={gdir}/procs.txt", "--procs=4", "--cpu_limit=360", *OPT]
    with open(f"{OUT}/logs/last_round.log", "a") as fh:
        p = subprocess.Popen(cmd, cwd=CODE, stdout=fh, stderr=subprocess.STDOUT)
        while p.poll() is None:
            if time.strftime("%H:%M", time.gmtime()) >= until or shutil.disk_usage("C:/").free < 0.8 * 1024**3:
                subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
                note("last round: stopped at the time or disk limit")
                break
            time.sleep(5)
    note("last round done")


def plantpts():
    """the midpoints plant10.py asks for"""
    gdir = D + "/gap10"
    grid = gdir + "/g_grid.jsonl"
    for _ in range(6):
        before = valued(grid)
        step("plant10", "third_zero.py", "points", *SEEDS, f"--seed={D}/radius12/g_grid.jsonl", f"--grid={grid}",
             f"--list={gdir}/plant_need.txt", f"--out={grid}", f"--dir={gdir}/pts", "--sa=0.1", "--sw=0.1",
             "--reach=1.5", "--rho=0.15", "--procs=6", "--cpu_limit=360", *OPT)
        subprocess.run([sys.executable, "plant10.py", f"--need={gdir}/plant_need.txt"], cwd=OUT)
        if not lines(gdir + "/plant_need.txt") or valued(grid) == before:
            break
    for mut in ((), ("--mutate=noplant",), ("--mutate=corners",)):
        step("plant10_checks", "-c", f"import runpy,sys;sys.argv[1:]={list(mut)!r};"
             f"runpy.run_path({OUT + '/plant10.py'!r},run_name='__main__')")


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
     "plant5": lambda: plant(5), "plant10": lambda: plant(10), "noise": noise, "repeat_b": repeat_b, "locate_b": locate_b, "resolve": lambda: step("resolve10", OUT + "/resolve10.py", "--until=17:25"), "finish10": finish10, "flips": flips, "locate10": locate10, "repeat12": repeat12, "check10": check10,
     "radius10_zero": radius10_zero, "last_round": last_round, "plantpts": plantpts}[sys.argv[1]]()
    note(f"phase {sys.argv[1]} done")
    open(f"{OUT}/done_{sys.argv[1]}", "w").close()
