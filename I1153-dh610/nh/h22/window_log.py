#!/usr/bin/env python3
"""#1153: the junk window of each Newton call of the M 384 walk, from the pilots' jsonl records.

    python3 window_log.py [--out CSV] JSONL [JSONL ...]
    python3 window_log.py --next JSONL [JSONL ...]
    python3 window_log.py --selftest [--mutate full_any|nogap_ignore|agree_skip]

A call's window is its w weakest right singular directions (pilot --junk w); junk of them (junk_sigma) are removed from the step
and the rest (weak_kept_sigma) carry Delta content and are solved. The window is full when every direction in it was removed
(no Delta-content direction left), and then the count of near-null directions is only bounded below: >= w. Columns: D, tag, call,
w, removed, delta_content, full, largest and smallest removed sigma, smallest and largest Delta-content sigma, max|dz| before the
removal, |F| after the call. With pilot --junk_edge K a record also holds junk_edge_sigma, the ascending singular values of a window
of w + K directions from the same LU (log only); then the columns sig_next (the one just outside the window), ratio_next (it over
the window's largest), gap (ratio_next >= 100) and agree_rel (the window's w values against the first w of junk_edge_sigma).

--next: the window of the next point (t5's rule, hc 06:15 UTC 14 Dec 2026): grown by 8 when some call's window is full and has no
gap; kept otherwise. Prints the width, or EDGE_MISMATCH (exit 2: agree_rel above 1e-2, drop --junk_edge and report), STOP (exit 3:
at 40 and full with no gap, stop at the call boundary and report), NOEDGE (exit 4: a full window without junk_edge_sigma).
"""
import csv
import glob
import json
import os
import re
import sys

COLS = ["D", "tag", "call", "w", "removed", "delta_content", "full", "sig_removed_max", "sig_removed_min", "sig_delta_min",
        "sig_delta_max", "sig_next", "ratio_next", "gap", "agree_rel", "dz_full", "F_after"]
GAP, AGREE, WMAX, STEP = 100.0, 1e-2, 40, 8


def edge(r, w, mutate=""):
    """(sigma just outside the window, its ratio to the window's largest, gap, agreement of the window's values with the edge
    window's first w), or None without junk_edge_sigma"""
    e, win = r.get("junk_edge_sigma"), sorted(r.get("junk_sigma", []) + r.get("weak_kept_sigma", []))
    if not e or len(e) <= w or not win:
        return None
    ratio = e[w] / win[-1]
    agree = 0.0 if mutate == "agree_skip" else max(abs(e[i] - win[i]) / win[i] for i in range(w))
    return e[w], ratio, (False if mutate == "nogap_ignore" else ratio >= GAP), agree



def row(D, tag, r, mutate=""):
    sk, sd = r.get("junk_sigma", []), r.get("weak_kept_sigma", [])
    w = len(sk) + len(sd)
    full = (len(sk) > 0) if mutate == "full_any" else (w > 0 and len(sd) == 0)
    g = lambda v, f: f"{f(v):.3e}" if v else ""  # noqa: E731
    ed = edge(r, w, mutate)
    ex = dict(sig_next=f"{ed[0]:.3e}", ratio_next=f"{ed[1]:.3g}", gap=int(ed[2]), agree_rel=f"{ed[3]:.2e}") if ed else {}
    return dict(ex, D=D, tag=tag, call=r["it"], w=w, removed=len(sk), delta_content=len(sd), full=int(full),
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


def decide(recs, mutate=""):
    """(next width or code word, exit code) from the call records of one point"""
    w_cur, grow = 0, False
    for r in recs:
        sk, sd = r.get("junk_sigma", []), r.get("weak_kept_sigma", [])
        w = len(sk) + len(sd)
        w_cur = max(w_cur, w)
        if w == 0 or sd:
            continue
        ed = edge(r, w, mutate)
        if ed is None:
            return "NOEDGE", 4
        if ed[3] > AGREE:
            return "EDGE_MISMATCH", 2
        grow = grow or not ed[2]
    if grow and w_cur >= WMAX:
        return "STOP", 3
    return str(w_cur + STEP if grow else w_cur), 0


def mkrec(w, nd, nxt, shift=1.0):
    """a call record of window w with nd Delta-content directions, sigmas 1e-12 ... and the first one outside at nxt x the largest"""
    win = [1e-12 * (1 + i) for i in range(w)]
    e = [x * shift for x in win] + [win[-1] * nxt, win[-1] * nxt * 2]
    return dict(it=1, F=1e-3, junk_sigma=win[:w - nd], weak_kept_sigma=win[w - nd:], dz_full=5.0, junk_edge_sigma=e)


def selftest(mutate):
    full = dict(it=1, F=1e-3, junk_sigma=[1e-9] * 16, weak_kept_sigma=[], dz_full=5.0)
    part = dict(it=2, F=1e-3, junk_sigma=[1e-9] * 6, weak_kept_sigma=[1e-8] * 10, dz_full=5.0)
    none = dict(it=3, F=1e-3, junk_sigma=[], weak_kept_sigma=[1e-8] * 8, dz_full=5.0)
    got = [row("3.0", "t", r, mutate)["full"] for r in (full, part, none)]
    cases = [("full, no gap, w 24 -> 32", [mkrec(24, 0, 5.0)], ("32", 0)),
             ("full, gap, w 24 -> 24", [mkrec(24, 0, 500.0)], ("24", 0)),
             ("not full, w 24 -> 24", [mkrec(24, 3, 5.0)], ("24", 0)),
             ("full, no gap, w 40 -> STOP", [mkrec(40, 0, 5.0)], ("STOP", 3)),
             ("edge disagrees -> EDGE_MISMATCH", [mkrec(24, 0, 5.0, shift=1.1)], ("EDGE_MISMATCH", 2)),
             ("full without edge -> NOEDGE", [dict(full)], ("NOEDGE", 4))]
    ok = got == [1, 0, 0] and row("3.0", "t", full)["w"] == 16 and row("3.0", "t", part)["w"] == 16
    print(f"selftest full flags {got} (want [1, 0, 0]): {'ok' if got == [1, 0, 0] else 'FAIL'}")
    for name, recs, want in cases:
        g = decide(recs, mutate)
        good = g == want
        ok = ok and good
        print(f"selftest {name}: got {g}, want {want}: {'ok' if good else 'FAIL'}")
    return 0 if ok else 1


def main():
    a = sys.argv[1:]
    mutate = a[a.index("--mutate") + 1] if "--mutate" in a else ""
    if "--selftest" in a:
        return selftest(mutate)
    if "--next" in a:
        recs = [json.loads(l) for f in a if not f.startswith("--") for l in open(f)]
        word, rc = decide([r for r in recs if "junk_sigma" in r])
        print(word)
        return rc
    out = a[a.index("--out") + 1] if "--out" in a else None
    files = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] not in ("--out", "--mutate"))]
    rows = [r for f in sorted(files) for r in rows_of(f)]
    wr = csv.DictWriter(open(out, "w", newline="") if out else sys.stdout, COLS)
    wr.writeheader()
    wr.writerows(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
