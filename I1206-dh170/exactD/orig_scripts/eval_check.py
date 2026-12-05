#!/usr/bin/env python3
"""#1206 independent evaluation of a coefficient file: mpmath at 60 digits, none of the refit's python-flint code.

Reads the file's c and n_s_exact, evaluates Delta(D) = sum c_k T_k(2 zeta - 1) at the direct rows from D 650 up (delta_all.csv at the pinned
commit, sigma = max(err, 1e-25), D 1414 aside) and at the ten tilted rows, and prints max |formula - Delta| / sigma over each group. It passes when that stays within the file's own
max_abs_residual_over_sigma. The control evaluates the same file with the decimal n_s instead of n_s_exact: it must exceed that bound (a 7e-16 shift of n_s).
    python3 eval_check.py COEF.json [--commit fae52d9b] [--tilted FILE]
"""
import csv
import json
import os
import subprocess
import sys

import mpmath as mp

mp.mp.dps = 60
HERE = os.path.dirname(os.path.abspath(__file__))
HP = os.path.expanduser("~/Source/choptuik-1206")
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731


def delta_at(c, ns, D):
    u = (2 * (mp.mpf(D) - 2) - (1 + ns)) / (1 - ns)
    x = 2 * (u - mp.sqrt(u * u - 1)) - 1
    t0, t1, s = mp.mpf(1), x, c[0] + c[1] * x
    for k in range(2, len(c)):
        t0, t1 = t1, 2 * x * t1 - t0
        s += c[k] * t1
    return s


def main():
    j = json.load(open(sys.argv[1]))
    commit = arg("--commit", "fae52d9b")
    blob = subprocess.run(["git", "-C", HP, "show", f"{commit}:hp/data/delta_all.csv"], check=True, capture_output=True, text=True).stdout
    direct = [(float(r["D"]), mp.mpf(r["Delta"]), max(float(r["err"]), 1e-25)) for r in csv.DictReader(blob.splitlines())
              if r["kind"] == "direct" and float(r["D"]) >= 650 and float(r["D"]) != 1414.0]
    tilted = [(float(r["D"]), mp.mpf(r["Delta"]), float(r["sigma"])) for r in csv.DictReader(open(arg("--tilted", os.path.join(HERE, "..", "step1", "tilted_points.csv"))))]
    c = [mp.mpf(v) for v in j["c"]]
    res = {}
    for label, ns in (("n_s_exact", mp.mpf(j["n_s_exact"])), ("control, decimal n_s", mp.mpf(str(j["n_s"])))):
        out = {}
        for name, rows in (("direct D>=650", direct), ("tilted", tilted)):
            m = max(((abs(delta_at(c, ns, D) - dl) / s, D) for D, dl, s in rows))
            out[name] = (float(m[0]), m[1])
            print(f"{os.path.basename(sys.argv[1])}  {label:22s} {name:14s} max |r|/sigma {float(m[0]):10.3g} at D {m[1]:g}  ({len(rows)} rows)")
        res[label] = out
    top = j["max_abs_residual_over_sigma"]     # the producer's max over every row it fitted, so it bounds the same quantity on a subset
    ok = max(res["n_s_exact"][g][0] for g in res["n_s_exact"]) <= top * 1.001
    ctl = res["control, decimal n_s"]["direct D>=650"][0] > top
    print(f"producer's max |r|/sigma over all its rows {top:.3g}: evaluation {'within it' if ok else 'EXCEEDS it'}; control {'fires' if ctl else 'DOES NOT FIRE'}")
    sys.exit(0 if ok and ctl else 1)


if __name__ == "__main__":
    main()
