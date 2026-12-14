#!/usr/bin/env python3
"""#1153: the junk window of each Newton call of the M 384 walk, from the pilots' jsonl records.

    python3 window_log.py [--out CSV] JSONL [JSONL ...]
    python3 window_log.py --selftest [--mutate full_any]

A call's window is its w weakest right singular directions (pilot --junk w); junk of them (junk_sigma) are removed from the step
and the rest (weak_kept_sigma) carry Delta content and are solved. The window is full when every direction in it was removed
(no Delta-content direction left), and then the count of near-null directions is only bounded below: >= w. Columns: D, tag, call,
w, removed, delta_content, full, largest and smallest removed sigma, smallest and largest Delta-content sigma, max|dz| before the
removal, |F| after the call. The pilot does not compute the singular value just outside the window.
"""
import csv
import glob
import json
import os
import re
import sys

COLS = ["D", "tag", "call", "w", "removed", "delta_content", "full", "sig_removed_max", "sig_removed_min", "sig_delta_min",
        "sig_delta_max", "dz_full", "F_after"]


def row(D, tag, r, mutate=""):
    sk, sd = r.get("junk_sigma", []), r.get("weak_kept_sigma", [])
    w = len(sk) + len(sd)
    full = (len(sk) > 0) if mutate == "full_any" else (w > 0 and len(sd) == 0)
    g = lambda v, f: f"{f(v):.3e}" if v else ""  # noqa: E731
    return dict(D=D, tag=tag, call=r["it"], w=w, removed=len(sk), delta_content=len(sd), full=int(full),
                sig_removed_max=g(sk, max), sig_removed_min=g(sk, min), sig_delta_min=g(sd, min), sig_delta_max=g(sd, max),
                dz_full=f"{r['dz_full']:.3e}" if "dz_full" in r else "", F_after=f"{r['F']:.3e}")


def rows_of(path, mutate=""):
    m = re.match(r"(.+?)_D([0-9.]+)_M\d+\.jsonl$", os.path.basename(path))
    tag, D = (m.group(1), m.group(2)) if m else (os.path.basename(path), "")
    out = []
    for line in open(path):
        r = json.loads(line)
        if "junk_sigma" in r:
            out.append(row(D, tag, r, mutate))
    return out


def selftest(mutate):
    full = dict(it=1, F=1e-3, junk_sigma=[1e-9] * 16, weak_kept_sigma=[], dz_full=5.0)
    part = dict(it=2, F=1e-3, junk_sigma=[1e-9] * 6, weak_kept_sigma=[1e-8] * 10, dz_full=5.0)
    none = dict(it=3, F=1e-3, junk_sigma=[], weak_kept_sigma=[1e-8] * 8, dz_full=5.0)
    got = [row("3.0", "t", r, mutate)["full"] for r in (full, part, none)]
    ok = got == [1, 0, 0] and row("3.0", "t", full)["w"] == 16 and row("3.0", "t", part)["w"] == 16
    print(f"selftest full flags {got} (want [1, 0, 0]): {'ok' if ok else 'FAIL'}")
    return 0 if ok else 1


def main():
    a = sys.argv[1:]
    mutate = a[a.index("--mutate") + 1] if "--mutate" in a else ""
    if "--selftest" in a:
        return selftest(mutate)
    out = a[a.index("--out") + 1] if "--out" in a else None
    files = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] not in ("--out", "--mutate"))]
    rows = [r for f in sorted(files) for r in rows_of(f)]
    wr = csv.DictWriter(open(out, "w", newline="") if out else sys.stdout, COLS)
    wr.writeheader()
    wr.writerows(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
