#!/usr/bin/env python3
"""#1153: the junk window of each Newton call of the M 384 walk, from the pilots' jsonl records.

    python3 window_log.py [--out CSV] JSONL [JSONL ...]
    python3 window_log.py --next JSONL [JSONL ...]
    python3 window_log.py --selftest [--real JSONL] [--mutate full_any|nogap_ignore|agree_skip|agree_all|top_own|lost_zero|noscope|scope10]

A call's window is its w weakest right singular directions (pilot --junk w); junk of them (junk_sigma) are removed from the step
and the rest (weak_kept_sigma) carry Delta content and are solved. The window is full when every direction in it was removed
(no Delta-content direction left), and then the count of near-null directions is only bounded below: >= w. Columns: D, tag, call,
w, removed, delta_content, full, largest and smallest removed sigma, smallest and largest Delta-content sigma, max|dz| before the
removal, |F| after the call. With pilot --junk_edge K a record also holds junk_edge_sigma e, the ascending singular values of a
window of w + K directions from the same LU (log only); then the columns sig_next (e[w], the one just outside the window),
ratio_next (it over the window's top e[w-1]), gap (ratio_next >= 100), agree_rel and agree_n. The columns lost_kept (the Delta-content
directions that carry the 1e100 sentinel, a Ritz value that was not positive, which the step solves along anyway; t5, hc of 14 Dec
2026) and lam (the call's line-search factor) are there to see whether a small lam goes with lost values among the kept ones.

Rayleigh-Ritz values near a window's top are not converged and the wider window's are the better ones (t5, hc of 14 Dec
2026; planted: the 4th value read 0.639 in a window of 6, 0.0779 in a window of 10, true 0.5). So:
  top        the window's top for the rule is e[w-1], not the step window's largest value;
  agreement  only the step's window values sigma_j below 1e-2 x top are compared, each against e[j] to 1e-2 relative (agree_rel
             is the largest such difference, agree_n their number); at least one is needed, else the edge cannot be trusted.
A value >= 1e100 is the driver's 1/sqrt(1e-300) for a Ritz value that is not positive (lost to rounding; seen at D 3.0150 in 3 of
a window of 24): it is not a sigma. It is left out of the agreement set; when e[w-1] is one, the top is the largest finite value of
e[:w] and e[w] (also lost) counts as a gap.

Resolution scope (t5, hc of 14 Dec 2026): ev = 1/sigma^2 of V^T (J^T J)^-1 V carries rounding of about eps / sigma_min^2, so a Ritz value is
resolved only below sigma_min / sqrt(eps) = sigma_min x 6.7e7 (RES; sigma_min the smallest finite value of the step's window). A comparison past the
arithmetic's resolution is not a test, so the agreement set is further cut to the values below a tenth of that bound (sigma_min x 6.7e6, SCOPE), where
the 1e-2 bar stays. The values the top rule would compare but the scope drops are listed as unresolved with the bound (stderr of --next; columns
unres_n and res_bound of the CSV). Check at D 3.01475 call 3 (sigma_min 2.2e-18, bound 1.5e-10): the pair 1.0631e-10 against 1.0783e-10 is unresolved
(rc 0); the same pair at 1.0e-12 is compared and gives EDGE_MISMATCH (rc 2).

--next: the window of the next point (t5's rule, hc 06:15 UTC 14 Dec 2026): grown by 8 when some call's window is full and has no
gap (e[w] < 100 x e[w-1]); kept otherwise. Prints the width, or EDGE_MISMATCH (exit 2: any call with an edge whose agreement set
is empty or differs by more than 1e-2: drop --junk_edge and report), STOP (exit 3: at 40 and full with no gap, stop at the call
boundary and report), NOEDGE (exit 4: a full window without junk_edge_sigma).
"""
import csv
import json
import os
import re
import sys

COLS = ["D", "tag", "call", "w", "removed", "delta_content", "lost_kept", "full", "sig_removed_max", "sig_removed_min",
        "sig_delta_min", "sig_delta_max", "sig_next", "ratio_next", "gap", "agree_rel", "agree_n", "lam", "dz_full", "F_after",
        "unres_n", "res_bound"]
GAP, AGREE, WMAX, STEP, SET_FRAC, LOST = 100.0, 1e-2, 40, 8, 1e-2, 1e100
RES, SCOPE = 6.7e7, 0.1   # 1 / sqrt(eps); the fraction of sigma_min x RES below which values are compared


def edge(r, w, mutate=""):
    """None without junk_edge_sigma; else dict(nxt e[w], top, ratio nxt / top, gap, agree the largest relative difference over
    the agreement set (None when it is empty), n its size, unres the window values the top rule compares but the resolution scope drops,
    bound sigma_min x RES (None when no finite value))"""
    e, win = r.get("junk_edge_sigma"), sorted(r.get("junk_sigma", []) + r.get("weak_kept_sigma", []))
    if not e or len(e) <= w or len(win) != w or not win:
        return None
    top = e[w - 1]
    if top >= LOST:
        top = max([x for x in e[:w] if x < LOST], default=LOST)
    if mutate == "top_own":
        top = win[-1]
    ratio = e[w] / top
    fin = [x for x in win if x < LOST]
    bound = fin[0] * RES if fin else None
    scope = {"noscope": float("inf"), "scope10": bound * 10 if bound else 0.0}.get(mutate, bound * SCOPE if bound else 0.0)
    cand = [i for i in range(w) if win[i] < LOST and (mutate == "agree_all" or win[i] < SET_FRAC * top)]
    j = [i for i in cand if win[i] < scope]
    unres = [win[i] for i in cand if win[i] >= scope]
    agree = max(abs(e[i] - win[i]) / win[i] for i in j) if j else None
    if mutate == "agree_skip":
        agree, j = 0.0, j or [0]
    return dict(nxt=e[w], top=top, ratio=ratio, gap=False if mutate == "nogap_ignore" else ratio >= GAP, agree=agree, n=len(j),
                unres=unres, bound=bound)


def mismatch(ed):
    return ed["n"] == 0 or ed["agree"] > AGREE


def row(D, tag, r, mutate=""):
    sk, sd = r.get("junk_sigma", []), r.get("weak_kept_sigma", [])
    w = len(sk) + len(sd)
    full = (len(sk) > 0) if mutate == "full_any" else (w > 0 and len(sd) == 0)
    g = lambda v, f: f"{f(v):.3e}" if v else ""  # noqa: E731
    ed = edge(r, w, mutate)
    ex = dict(sig_next=f"{ed['nxt']:.3e}", ratio_next=f"{ed['ratio']:.3g}", gap=int(ed["gap"]),
              agree_rel="" if ed["agree"] is None else f"{ed['agree']:.2e}", agree_n=ed["n"], unres_n=len(ed["unres"]),
              res_bound="" if ed["bound"] is None else f"{ed['bound']:.3e}") if ed else {}
    lost = 0 if mutate == "lost_zero" else sum(x >= LOST for x in sd)
    return dict(ex, D=D, tag=tag, call=r["it"], w=w, removed=len(sk), delta_content=len(sd), lost_kept=lost, full=int(full),
                lam=f"{r['lam']:g}" if "lam" in r else "",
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
        if w == 0:
            continue
        ed = edge(r, w, mutate)
        if ed is not None and mismatch(ed):
            return "EDGE_MISMATCH", 2
        if sd:
            continue
        if ed is None:
            return "NOEDGE", 4
        grow = grow or not ed["gap"]
    if grow and w_cur >= WMAX:
        return "STOP", 3
    return str(w_cur + STEP if grow else w_cur), 0


def unresolved_lines(recs, mutate=""):
    """one line per call whose agreement set lost values to the resolution scope: the values and the bound"""
    out = []
    for r in recs:
        w = len(r.get("junk_sigma", [])) + len(r.get("weak_kept_sigma", []))
        ed = edge(r, w, mutate) if w else None
        if ed and ed["unres"]:
            out.append(f"call {r.get('it')}: {len(ed['unres'])} unresolved (compared {ed['n']}, agree "
                       f"{'none' if ed['agree'] is None else format(ed['agree'], '.2e')}): "
                       f"{', '.join(f'{x:.4e}' for x in ed['unres'])}; bound {ed['bound']:.3e} = sigma_min x {RES:.1e}, "
                       f"scope {ed['bound'] * SCOPE:.3e}")
    return out


def pair_rec(lowtop, a, b, ea, eb, smin=2e-18, w=24, nd=3):
    """a window of w values: w - 4 geometric ones from smin to lowtop, the pair a, b (the edge reads ea, eb), then 2.4e-8 and 7.07e-8"""
    low = [smin * (lowtop / smin) ** (i / (w - 5)) for i in range(w - 4)]
    own = low + [a, b, 2.4e-8, 7.07e-8]
    e = low + [ea, eb, 2.4e-8, 7.07e-8] + [7.07e-8 * (1 + 0.4 * (1 + i)) for i in range(8)]
    return dict(it=3, F=1e-9, junk_sigma=own[:w - nd], weak_kept_sigma=own[w - nd:], dz_full=0.65, junk_edge_sigma=e)


def moved_pair(r, scale):
    """the call record r with the two window values that sit nearest 1e-10 (and their edge partners) scaled by scale, the window and edge
    re-sorted together: the same pair, with the same relative drift, at another sigma"""
    win = sorted(r["junk_sigma"] + r["weak_kept_sigma"])
    e = list(r["junk_edge_sigma"])
    w = len(win)
    k = [i for i in range(w) if 5e-11 < win[i] < 2e-10]
    assert len(k) == 2, k
    pr = [(x * scale if i in k else x, e[i] * scale if i in k else e[i]) for i, x in enumerate(win)]
    pr.sort()
    nd = len(r["weak_kept_sigma"])
    return dict(r, junk_sigma=[p[0] for p in pr[:w - nd]], weak_kept_sigma=[p[0] for p in pr[w - nd:]],
                junk_edge_sigma=[p[1] for p in pr] + e[w:])


def planted(w, nd, nxt, top_off=1.0, low_off=1.0, k=8, own=None, e_top=None):
    """a call record of window w with nd Delta-content directions: window sigma_j 10^(-17 + 8 j / (w - 1)), an edge window of
    w + k values that agrees with them but for the top quarter, where the step's window reads top_off times the edge's (the
    unconverged Ritz values of the narrow window; the wider window's are right), and the low part, where the edge reads
    low_off times; e[w] is nxt times the edge's top e[w-1]"""
    win = own or [10 ** (-17 + 8 * j / (w - 1)) for j in range(w)]
    e = [x * (low_off if j < 3 * w // 4 else 1.0) for j, x in enumerate(win)]
    if e_top:
        e[-1] = e_top
    own = [x * (top_off if j >= 3 * w // 4 else 1.0) for j, x in enumerate(win)]
    e += [e[-1] * nxt * (1 + i) for i in range(k)]
    return dict(it=1, F=1e-3, junk_sigma=own[:w - nd], weak_kept_sigma=own[w - nd:], dz_full=5.0, junk_edge_sigma=e)


def selftest(mutate, real=None):
    full = dict(it=1, F=1e-3, junk_sigma=[1e-9] * 16, weak_kept_sigma=[], dz_full=5.0)
    part = dict(it=2, F=1e-3, junk_sigma=[1e-9] * 6, weak_kept_sigma=[1e-8] * 10, dz_full=5.0)
    none = dict(it=3, F=1e-3, junk_sigma=[], weak_kept_sigma=[1e-8] * 8, dz_full=5.0)
    got = [row("3.0", "t", r, mutate)["full"] for r in (full, part, none)]
    lostrec = dict(it=2, F=1e-11, lam=0.0625, junk_sigma=[1e-9] * 17, weak_kept_sigma=[1e150] * 4 + [3e-8] * 3, dz_full=0.4)
    lk = row("3.0", "t", lostrec, mutate)
    lkgot = (lk["lost_kept"], lk["lam"], row("3.0", "t", part, mutate)["lost_kept"])
    lost = planted(24, 3, 5.0)                      # the Ritz values of the window's top three lost, as at D 3.0150 call 1
    lost["weak_kept_sigma"] = [1e150] * 3
    lost["junk_edge_sigma"][21:] = [1e150] * 11
    narrow = [10 ** (-17 + 8 * j / 23) for j in range(24)]
    cases = [("full, no gap, w 24 -> 32", [planted(24, 0, 5.0)], ("32", 0)),
             ("full, gap, w 24 -> 24", [planted(24, 0, 500.0)], ("24", 0)),
             ("not full, w 24 -> 24", [planted(24, 3, 5.0)], ("24", 0)),
             ("full, no gap, w 40 -> STOP", [planted(40, 0, 5.0)], ("STOP", 3)),
             ("full without edge -> NOEDGE", [dict(full)], ("NOEDGE", 4)),
             ("not full without edge -> kept", [dict(part)], ("16", 0)),
             # the step's window reads its top quarter at 3 x the wider window's: agreement over all w fails, over the set passes
             ("top quarter unconverged (x3), the rest agrees -> 32", [planted(24, 0, 5.0, top_off=3.0)], ("32", 0)),
             ("agreement set differs (low part x1.1) -> EDGE_MISMATCH", [planted(24, 0, 5.0, low_off=1.1)], ("EDGE_MISMATCH", 2)),
             ("not full, low part differs -> EDGE_MISMATCH", [planted(24, 3, 5.0, low_off=1.1)], ("EDGE_MISMATCH", 2)),
             ("empty agreement set -> EDGE_MISMATCH",
              [planted(24, 0, 5.0, own=[1e-9 * (1 + j / 100) for j in range(24)])], ("EDGE_MISMATCH", 2)),
             # e[w-1] 3x the window's top: e[w] / e[w-1] 66 (no gap, grow); against the window's own top it would read 200, a gap
             ("top is e[w-1], not the window's: no gap -> 32", [planted(24, 0, 66.0, e_top=3e-9, own=narrow)], ("32", 0)),
             ("lost Ritz values at the top, not full -> 24", [lost], ("24", 0)),
             # sigma_min 2e-18: bound 1.3e-10, scope 1.3e-11. The pair at 1.06e-10 is past the scope (D 3.01475 call 3): not compared, rc 0
             ("scope: the pair 1.0488e-10, 1.0631e-10 vs 1.0502e-10, 1.0783e-10 is unresolved -> 24",
              [pair_rec(1e-11, 1.0488e-10, 1.0631e-10, 1.0502e-10, 1.0783e-10)], ("24", 0)),
             # the same pair (same drifts) at 1e-12, below the scope: compared, 1.4e-2 > 1e-2
             ("scope: the pair at 1.0e-12 is compared -> EDGE_MISMATCH",
              [pair_rec(1e-13, 9.865e-13, 1.0e-12, 9.878e-13, 1.0143e-12)], ("EDGE_MISMATCH", 2))]
    unres = unresolved_lines([pair_rec(1e-11, 1.0488e-10, 1.0631e-10, 1.0502e-10, 1.0783e-10)], mutate)
    listed = len(unres) == 1 and "1.0488e-10, 1.0631e-10" in unres[0]
    print(f"selftest the unresolved pair is listed with the bound {unres} : {'ok' if listed else 'FAIL'}")
    ok = got == [1, 0, 0] and row("3.0", "t", full)["w"] == 16 and row("3.0", "t", part)["w"] == 16 and listed
    print(f"selftest full flags {got} (want [1, 0, 0]): {'ok' if got == [1, 0, 0] else 'FAIL'}")
    ok = ok and lkgot == (4, "0.0625", 0)
    print(f"selftest lost_kept and lam of a call with 4 lost of 7 kept {lkgot} (want (4, '0.0625', 0)): "
          f"{'ok' if lkgot == (4, '0.0625', 0) else 'FAIL'}")
    if real:
        r3 = [json.loads(l) for l in open(real)]
        r3 = [r for r in r3 if r.get("it") == 3 and "junk_sigma" in r][0]
        cases += [("real call 3 (the 19:55 pair, sigma_min 2.2e-18) -> 24", [r3], ("24", 0)),
                  ("real call 3 with the pair moved to 1.0e-12 -> EDGE_MISMATCH", [moved_pair(r3, 1.0e-12 / 1.0631e-10)], ("EDGE_MISMATCH", 2))]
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
        return selftest(mutate, a[a.index("--real") + 1] if "--real" in a else None)
    if "--next" in a:
        recs = [json.loads(l) for f in a if not f.startswith("--") for l in open(f)]
        recs = [r for r in recs if "junk_sigma" in r]
        word, rc = decide(recs)
        print(word)
        for line in unresolved_lines(recs):
            print(line, file=sys.stderr)
        return rc
    out = a[a.index("--out") + 1] if "--out" in a else None
    files = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] not in ("--out", "--mutate", "--real"))]
    rows = [r for f in sorted(files) for r in rows_of(f)]
    wr = csv.DictWriter(open(out, "w", newline="") if out else sys.stdout, COLS)
    wr.writeheader()
    wr.writerows(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
