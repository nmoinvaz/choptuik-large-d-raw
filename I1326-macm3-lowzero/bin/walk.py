"""Walk a tuned state along a straight line in (A, w) with third_zero.py tune at fixed M (bin/tune.sh, 600 s a point).
usage: walk.py M RHO DIR START A0 w0 A1 w1 [dA0] [max_move]
START is a tune record or a comma list p at (A0, w0). A step that fails or moves the tuned harmonics more than max_move
from the predicted start is halved; two steps with at most 3 evaluations double it, up to dA0. DIR/walk.jsonl has a
row per try."""
import json
import math
import os
import shutil
import subprocess
import sys

OUT = os.path.expanduser("~/Source/out-1326x3")
M, rho, D, start = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
A0, w0, A1, w1 = (float(x) for x in sys.argv[5:9])
dA0 = float(sys.argv[9]) if len(sys.argv) > 9 else 0.15
max_move = float(sys.argv[10]) if len(sys.argv) > 10 else 0.05
os.makedirs(D, exist_ok=True)


def tune(name, t, src):
    out = os.path.join(D, name + ".json")
    A, w = A0 + t * (A1 - A0), w0 + t * (w1 - w0)
    rc = subprocess.call([os.path.join(OUT, "bin/tune.sh"), out, f"{A:.9f}", f"{w:.9f}", src, str(M), rho,
                          "--h_lin=1e30", *os.environ.get("WALK_EXTRA", "").split()])
    row = {"name": name, "t": t, "A": round(A, 9), "w": round(w, 9), "rc": rc, "from": src[-60:]}
    ok = rc == 0
    if os.path.exists(out):
        with open(out) as fh:
            d = json.load(fh)
        row.update({"status": d["status"], "evals": d["evals"], "sec": round(d["sec"]), "r1": d["r1"]})
        ok = ok and d["status"] == "converged"
        if ok:
            p = [float(x) for x in d["p_tuned"]]
            row["moved"] = max(abs(a - float(b)) for a, b in zip(p[2:], d["p_start"][2:]))
            F = [p[0]] + [math.hypot(p[k], p[k + 1]) for k in range(2, M + 1, 2)]
            row["ratios"] = [round(b / a, 4) for a, b in zip(F, F[1:])]
            row["p"] = [round(x, 6) for x in p[2:]]
            if t > 0 and row["moved"] > max_move:
                ok = False
    row["ok"] = ok
    with open(os.path.join(D, "walk.jsonl"), "a") as fh:
        fh.write(json.dumps(row) + "\n")
    print(json.dumps(row), flush=True)
    return ok, out, row


if os.path.exists(start):
    prev = os.path.join(D, "s0.json")
    shutil.copy(start, prev)
else:
    ok, prev, _ = tune("s0", 0.0, start)
    if not ok:
        sys.exit("start did not tune")
dt0 = dA0 / abs(A1 - A0)
dt, t, n, easy = dt0, 0.0, 0, 0
while t < 1 - 1e-12:
    h = min(dt, 1 - t)
    n += 1
    ok, out, row = tune(f"s{n}", t + h, prev)
    if ok:
        t, prev = t + h, out
        easy = easy + 1 if row["evals"] <= 3 else 0
        if easy >= 2 and dt < dt0:
            dt, easy = min(2 * dt, dt0), 0
    else:
        dt, easy = h / 2, 0
        if dt < dt0 / 8:
            sys.exit(f"stopped at t = {t:.4f}: the step fell below dA0/8")
print("walk reached the end")
