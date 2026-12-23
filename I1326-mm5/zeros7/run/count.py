"""Driver of the M = 3 count: cells -> list of midpoints and unresolved corners -> points, until nothing is left.
A corner that stays unusable after a try gets the midpoint to its nearest valued neighbour first (continuation)."""
import csv, json, os, re, subprocess, sys, time

H = os.path.expanduser("~/Source")
CODE = H + "/choptuik-1326y/solver/inner_stokes/third_zero.py"
IN = H + "/in-1326y/I1326-sprite/full"
C = H + "/out-1326y/count"
NEW = C + "/n_grid.jsonl"
PY = H + "/venv-1274/bin/python"
BOX = ["--A=3.9,0.1,17", "--w=0.95,0.05,12"]
TUNE = ["--M=3", "--h_lin=1e30", "--prec=128", "--num_tol=1e-22", "--num_n=20", "--rho=0.12"]


def grids():
    return [f"--grid={IN}/c_grid.jsonl", f"--grid={IN}/r_grid.jsonl"] + ([f"--grid={NEW}"] if os.path.exists(NEW) else [])


def front(k):
    ax, ay, bx, by = 43.0, 22.0, 51.0, 28.0
    x, y = k[0] / 0.1, k[1] / 0.05
    t = max(0.0, min(1.0, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
    return ((x - ax - t * (bx - ax)) ** 2 + (y - ay - t * (by - ay)) ** 2) ** 0.5


def cells(tag):
    out = subprocess.run([PY, "-B", CODE, "cells", *grids(), *BOX, f"--need={C}/need_{tag}.txt",
                          f"--cells={C}/cells_{tag}.csv", f"--csv={C}/points_{tag}.csv"],
                         capture_output=True, text=True, check=True).stdout
    print(f"--- {tag}\n{out}", flush=True)


tries = {}
for rnd in range(11, 51):
    cells(f"r{rnd}")
    need = [tuple(float(x) for x in line.split(",")) for line in open(f"{C}/need_r{rnd}.txt") if line.strip()]
    val = []
    for r in csv.DictReader(open(f"{C}/points_r{rnd}.csv")):
        if r["r1_re"]:
            val.append((float(r["A"]), float(r["w_over_winf"])))
    have = set(val)
    bad = set()
    for r in csv.DictReader(open(f"{C}/cells_r{rnd}.csv")):
        if r["class"] == "INCOMPLETE":
            for a, w in re.findall(r"\(([0-9.]+), ([0-9.]+)\):", r["reason"]):
                bad.add((float(a), float(w)))
    todo = [k for k in need if tries.get(k, 0) < 4]
    for k in todo:
        tries[k] = tries.get(k, 0) + 1
    for k in bad:
        n = tries.get(k, 0)
        if n >= 4 or k in todo:
            continue
        tries[k] = n + 1
        if n % 2 == 0:
            todo.append(k)
        else:
            q = min(val, key=lambda q: ((q[0] - k[0]) / 0.1) ** 2 + ((q[1] - k[1]) / 0.05) ** 2)
            m = (round((k[0] + q[0]) / 2, 9), round((k[1] + q[1]) / 2, 9))
            if m not in have:
                todo.append(m)
    if not todo:
        break
    todo.sort(key=lambda k: (front(k), k))
    with open(f"{C}/list_r{rnd}.txt", "w") as fh:
        fh.writelines(f"{a},{w}\n" for a, w in todo)
    print(f"round {rnd}: {len(todo)} points, {time.strftime('%H:%M:%S', time.gmtime())} UTC", flush=True)
    pr = subprocess.Popen([PY, "-u", "-B", CODE, "points", *grids(), f"--list={C}/list_r{rnd}.txt", f"--out={NEW}",
                           f"--dir={C}/r{rnd}_pts", "--procs=4", f"--procs_file={C}/procs", "--ordered", *TUNE])
    while pr.poll() is None:
        try:
            want = int(open(f"{C}/want").read())
        except (OSError, ValueError):
            want = 4
        load = os.getloadavg()[0]
        with open(f"{C}/procs", "w") as fh:
            fh.write(str(min(want, 3) if load > 20 else want))
        if load > 20:
            print(f"load {load:.1f}: procs held at {min(want, 3)}", flush=True)
        time.sleep(20)
    if pr.returncode:
        sys.exit(f"points exit {pr.returncode}")
cells("final")
print("count done", time.strftime("%H:%M:%S", time.gmtime()), "UTC")
