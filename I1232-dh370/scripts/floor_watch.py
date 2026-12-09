"""Floor watcher of criteria.md A11: refit log10 max|F| against Re D every 0.5 units, stop the unit after two predicting refits in a row.
usage: floor_watch.py JSONL UNIT [--im 2.0] [--start 10] [--dry]   (--dry reads once, prints the refit rows, stops nothing)"""
import argparse, json, subprocess, sys, time
import numpy as np

SOLVE_RULE, WINDOWS, STEP, TARGET = 1e-6, (0.6, 1.5, 2.5), 0.5, 3.0


def crossings(pts):
    """pts: [(re, floor)] sorted by descending re -> the Re D at which each window's line crosses SOLVE_RULE (-inf: never)"""
    lo = pts[-1][0]
    out = []
    for w in WINDOWS:
        sel = [(x, f) for x, f in pts if x <= lo + w]
        if len(sel) < 3:
            out.append(float("nan"))
            continue
        a, b = np.polyfit([x for x, _ in sel], [np.log10(f) for _, f in sel], 1)
        out.append((np.log10(SOLVE_RULE) - b) / a if a < 0 else float("-inf"))
    return out


def verdict(cs):
    c = [x for x in cs if not np.isnan(x)]
    return len(c) == len(WINDOWS) and float(np.median(c)) > TARGET


def refits(recs, start):
    """one (re, crossings, predicts) row per 0.5 units of Re D done, from 2.5 units on"""
    pts = sorted({r["D_re"]: r["maxF"] for r in recs}.items(), reverse=True)
    rows, k = [], 5
    while True:
        edge = start - STEP * k
        sub = [(x, f) for x, f in pts if x >= edge - 1e-9]
        if not sub or sub[-1][0] > edge + 0.25:
            break
        cs = crossings(sub)
        rows.append((sub[-1][0], cs, verdict(cs)))
        k += 1
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("jsonl")
    ap.add_argument("unit")
    ap.add_argument("--im", type=float, default=2.0)
    ap.add_argument("--start", type=float, default=10.0)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    seen = 0
    while True:
        recs = [r for r in map(json.loads, open(a.jsonl)) if r["ok"] and r["D_im"] == a.im]
        rows = refits(recs, a.start)
        for i in range(seen, len(rows)):
            re, cs, v = rows[i]
            print(f"{time.strftime('%F %H:%M:%S', time.gmtime())} refit at Re D {re:.4f}: crossings 0.6/1.5/2.5 = "
                  + " ".join(f"{c:.2f}" for c in cs) + f"  predicts before {TARGET}: {v}", flush=True)
        seen = len(rows)
        if len(rows) >= 2 and rows[-1][2] and rows[-2][2]:
            print("STOP RULE: two refits in a row predict the 1e-6 crossing before 3.0", flush=True)
            if not a.dry:
                subprocess.run(["systemctl", "--user", "stop", a.unit])
            return
        if a.dry:
            return
        time.sleep(60)


if __name__ == "__main__":
    main()
