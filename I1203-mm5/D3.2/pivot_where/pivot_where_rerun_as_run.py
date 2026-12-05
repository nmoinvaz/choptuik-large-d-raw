#!/usr/bin/env python3
"""#1203: where the smallest and largest LU pivots of D_out's and D_m's mode matrices sit, at one lam.

    python3 pivot_where.py STATE LAM OUT.json --expect=shared|own [--stored=SCAN_A.jsonl] [--threads=N] [--hmax=0.05]
    python3 pivot_where.py --recheck=OUT.json --expect=shared|own
    python3 pivot_where.py --selftest [--mutate=plant|prefix|lu|stored|expect]

Run it from hp/ of the code checkout with its interpreter (it imports mode_matched).

Why: at D 3.1 the kernel's smallest and largest pivots of D_out and D_m were bit-identical at all three scan A points while
ln|det| differed by about 1900. The mode matrix is factored column by column with partial pivoting over whole columns, so pivot k
depends on columns 0..k only. If the two matrices have bit-identical columns 0..P-1 (hi and lo parts, every row), their pivots 0..P-1
are bit-identical, and a pivot extreme inside that prefix is the same in both with no sharing of buffers. This script builds both
matrices with each solver's own mode_matrix, finds P, factors each hi part with scipy's float64 LU (pivot ratios here are far above
1e-16, so its pivot order agrees with the double-double kernel's), and reports the position (column k, original row) of the smallest
and largest |u_kk| of each, the extremes over k < P (shared prefix) and over k >= P (each matrix's own columns), and the split of
ln|det| between the two ranges.

Checks (each can fail; exit 1 on a failure):
  kernel   the kernel's own mode_det (a fresh matrix and its double-double LU) reproduces --stored's pmin, pmax, ln|det| bit for bit
  lu64     the float64 LU's smallest and largest |u_kk| and sum ln|u_kk| agree with the kernel's to 1e-6 relative (ln to 1e-9 relative)
  prefix   the float64 LU's pivots k < P are bit-identical in the two matrices (the argument above)
  extremes --expect=shared: all four extremes (smallest and largest pivot of D_out and of D_m) lie at k < P and D_out's are D_m's columns;
           --expect=own: at least one extreme lies at k >= P. The expectation is an argument of the run (the outcome predicted before it),
           so the exit code is 1 only when a check failed. --recheck re-evaluates this check on a stored OUT.json without recomputing.
--selftest runs the same checks on two synthetic matrices that share their first P columns, with planted pivots at known
columns (the locator must return them), and a mutation for each check, each of which must fail it: --mutate=plant moves the claimed
position by one, --mutate=prefix scales column P - 1 of B by 1 + 1e-9 after P is found, --mutate=lu halves column 0 of A after the
planted pmin, pmax and ln|det| are fixed, --mutate=stored perturbs the stored row's ln|det| by 1e-9, --mutate=expect asks the extremes
check for the wrong outcome. The real-data run has no mutation flags: its mutations are these (the same expressions); the extremes
check's controls on real data are --recheck on a stored JSON with the other --expect.
"""
import json
import math
import os
import sys

import numpy as np

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[1:] if a.startswith("--"))
mut = opt.get("mutate")
bad = []


def check(name, ok, text):
    print(f"{'ok  ' if ok else 'FAIL'} {name}: {text}", flush=True)
    if not ok:
        bad.append(name)


def lu_pivots(Mh):
    """float64 LU with partial pivoting: |u_kk|, and the original row that pivot k came from"""
    import scipy.linalg as sl
    lu, piv = sl.lu_factor(np.array(Mh, order="F"), check_finite=False)
    n = lu.shape[0]
    perm = np.arange(n)
    for i, p in enumerate(piv):
        perm[i], perm[p] = perm[p], perm[i]
    d = np.diag(lu)
    return np.abs(d), perm, float(np.log(np.abs(d)).sum())


def prefix_len(Ah, Al, Bh, Bl):
    """P = the first column in which the two matrices differ (hi or lo, any row); n when they are equal"""
    n = Ah.shape[1]
    for j in range(n):
        if not (np.array_equal(Ah[:, j], Bh[:, j]) and np.array_equal(Al[:, j], Bl[:, j])):
            return j
    return n


def same_row(s, k):
    """a stored scan A row and a fresh kernel determinant agree bit for bit"""
    return s is not None and all(s[q] == k[q] for q in ("sign", "ln", "pmin", "pmax"))


def lu64_ok(r, lnsum, k):
    """the float64 LU's extremes and sum of ln|u_kk| agree with the kernel's (1e-6 and 1e-9 relative)"""
    rel = lambda x, y: abs(x - y) / abs(y)
    return rel(r["pmin"], k["pmin"]) < 1e-6 and rel(r["pmax"], k["pmax"]) < 1e-6 and rel(lnsum, k["ln"]) < 1e-9


def runs(mask):
    """the index runs [a, b] of a boolean mask"""
    idx = np.flatnonzero(mask)
    if idx.size == 0:
        return []
    cut = np.flatnonzero(np.diff(idx) > 1)
    st = np.r_[idx[0], idx[cut + 1]]
    en = np.r_[idx[cut], idx[-1]]
    return [[int(a), int(b)] for a, b in zip(st, en)]


def describe(d, perm, P, tag):
    k_min, k_max = int(np.argmin(d)), int(np.argmax(d))
    sh, own = d[:P], d[P:]
    r = dict(tag=tag, kmin=k_min, rowmin=int(perm[k_min]), pmin=float(d[k_min]), kmax=k_max, rowmax=int(perm[k_max]),
             pmax=float(d[k_max]), ratio=float(d[k_min] / d[k_max]),
             shared=dict(n=int(P), min=float(sh.min()) if P else None, max=float(sh.max()) if P else None,
                         argmin=int(np.argmin(sh)) if P else None, argmax=int(np.argmax(sh)) if P else None,
                         sum_ln=float(np.log(sh).sum()) if P else 0.0),
             own=dict(n=int(len(d) - P), min=float(own.min()) if len(own) else None, max=float(own.max()) if len(own) else None,
                      argmin=int(P + np.argmin(own)) if len(own) else None, argmax=int(P + np.argmax(own)) if len(own) else None,
                      sum_ln=float(np.log(own).sum()) if len(own) else 0.0),
             smallest5=[[int(k), float(d[k])] for k in np.argsort(d)[:5]], largest5=[[int(k), float(d[k])] for k in np.argsort(d)[::-1][:5]])
    return r


def extremes_ok(res, P, expect):
    """res[w] holds kmin, kmax for w in out, m. shared: every extreme at k < P and D_out's columns are D_m's. own: some extreme at k >= P."""
    inside = all(res[w][q] < P for w in ("out", "m") for q in ("kmin", "kmax"))
    same = (res["out"]["kmin"], res["out"]["kmax"]) == (res["m"]["kmin"], res["m"]["kmax"])
    return (same and inside) if expect == "shared" else not inside


def selftest():
    rng = np.random.default_rng(7)
    n, P = 60, 40
    base = np.diag(np.ones(n)) + 0.01 * np.tril(rng.standard_normal((n, n)), -1)
    A = base.copy()
    A[10, 10], A[20, 20] = 1e-6, 1e3                       # planted smallest and largest pivots, inside the shared prefix
    A[11:, 10] = 0.0                                       # the small pivot must be its column's largest entry, or partial pivoting swaps it away
    B = A.copy()
    B[:, P:] = np.diag(np.full(n, 5.0))[:, P:] + 0.01 * np.tril(rng.standard_normal((n, n)), -1)[:, P:]   # own columns differ
    Z = np.zeros((n, n))
    p = prefix_len(A, Z, B, Z)
    check("selftest: shared prefix found", p == P, f"P {p} (planted {P})")
    truth = dict(sign=1.0, pmin=1e-6, pmax=1e3, ln=math.log(1e-6) + math.log(1e3))        # the planted matrix's own pivots, known by construction
    if mut == "lu":
        A, B = A.copy(), B.copy()
        A[:, 0] *= 0.5
        B[:, 0] *= 0.5                                      # pivot 0 changes in both, so the shared prefix stays identical
    if mut == "prefix":
        B = B.copy()
        B[:, P - 1] *= 1.0 + 1e-9
    dA, pmA, lnA = lu_pivots(A)
    dB, pmB, lnB = lu_pivots(B)
    ra, rb = describe(dA, pmA, p, "A"), describe(dB, pmB, p, "B")
    want = (11 if mut == "plant" else 10, 20)
    check("selftest: A's extremes at the planted columns", (ra["kmin"], ra["kmax"]) == want, f"found {(ra['kmin'], ra['kmax'])}, planted {want}")
    check("selftest: B's extremes at the planted columns", (rb["kmin"], rb["kmax"]) == want, f"found {(rb['kmin'], rb['kmax'])}, planted {want}")
    check("selftest: prefix pivots bit-identical", np.array_equal(dA[:p], dB[:p]), "pivots k < P of A and B")
    want_x = "own" if mut == "expect" else "shared"
    check(f"selftest: extremes of A and B, expect={want_x}", extremes_ok(dict(out=ra, m=rb), p, want_x), f"A k {(ra['kmin'], ra['kmax'])}, B k {(rb['kmin'], rb['kmax'])}, P {p}")
    C = A.copy()
    C[:, P:] = np.diag(np.full(n, 5.0))[:, P:] + 0.01 * np.tril(rng.standard_normal((n, n)), -1)[:, P:]
    C[50, 50] = 1e4                                         # a larger pivot among C's own columns
    dC, pmC, lnC = lu_pivots(C)
    rc = describe(dC, pmC, p, "C")
    check("selftest: extremes of C and A, expect=own", extremes_ok(dict(out=rc, m=ra), p, "own") and not extremes_ok(dict(out=rc, m=ra), p, "shared"),
          f"C k {(rc['kmin'], rc['kmax'])}, A k {(ra['kmin'], ra['kmax'])}, P {p}")
    check("selftest: own pivots differ", not np.array_equal(dA[p:], dB[p:]), "pivots k >= P of A and B")
    check("selftest: float64 LU against the planted pmin, pmax, ln|det|", lu64_ok(ra, lnA, truth),
          f"pmin {ra['pmin']:.6e} (planted 1e-6), pmax {ra['pmax']:.6e} (1e3), sum ln {lnA:.9f} ({truth['ln']:.9f})")
    stored = dict(truth, ln=truth["ln"] + (1e-9 if mut == "stored" else 0.0))
    check("selftest: a stored row reproduced bit for bit", same_row(stored, truth), f"ln {stored['ln']!r} against {truth['ln']!r}")


def main():
    if "selftest" in opt:
        selftest()
        print(f"pivot_where --selftest{(' --mutate=' + mut) if mut else ''}: {'PASS' if not bad else 'FAIL'}")
        sys.exit(1 if bad else 0)
    if "recheck" in opt:
        d = json.load(open(opt["recheck"]))
        ok = extremes_ok(dict(out=d["out"], m=d["mat"]), d["P"], opt.get("expect"))
        check(f"extremes (recheck of {os.path.basename(opt['recheck'])}), expect={opt.get('expect')}", ok,
              f"D_out k ({d['out']['kmin']}, {d['out']['kmax']}), D_m k ({d['mat']['kmin']}, {d['mat']['kmax']}), P {d['P']}")
        print(f"pivot_where --recheck: {'PASS' if not bad else 'FAIL'}")
        sys.exit(1 if bad else 0)
    if opt.get("expect") not in ("shared", "own"):
        sys.exit("pivot_where: --expect=shared|own is required (the outcome predicted before the run)")
    path, lam, outp = args[0], float(args[1]), args[2]
    sys.path.insert(0, os.getcwd())                         # run from hp/
    import mode_matched as mm
    c = mm.Case(path, dict(threads=opt.get("threads", "3"), hmax=opt.get("hmax", "0.05"), match="valley"))
    n_info = c.info()
    res = {}
    kern = {w: c.det(w, lam) for w in ("out", "m")}
    if "stored" in opt:
        st = {r["which"]: r for r in map(json.loads, open(opt["stored"])) if r.get("lam") == lam and r.get("which")}
        for w in ("out", "m"):
            s = st.get(w)
            ok = same_row(s, kern[w])
            check(f"kernel: D_{w} rerun reproduces the stored scan A row", ok,
                  f"pmin {kern[w]['pmin']!r} ln {kern[w]['ln']!r} (stored {s and s['pmin']!r}, {s and s['ln']!r})")
    mats = {}
    for w, s in (("out", c.out), ("m", c.mat)):
        Ph, Pl = s.mode_matrix(c.zh, c.zl, lam, 0.0)
        mats[w] = (np.array(np.asarray(Ph)), np.array(np.asarray(Pl)))
    n = mats["out"][0].shape[0]
    P = prefix_len(*mats["out"], *mats["m"])
    dif = (mats["out"][0] != mats["m"][0]) | (mats["out"][1] != mats["m"][1])
    cols, rows = runs(dif.any(axis=0)), runs(dif.any(axis=1))
    print(f"matrix {n} x {n} (M {c.M}, K {c.K}, match node {c.m}); the two matrices' first differing column P = {P}", flush=True)
    print(f"differing columns {cols[:12]}{' ...' if len(cols) > 12 else ''} ({sum(b - a + 1 for a, b in cols)} of {n}); "
          f"differing rows {rows[:12]}{' ...' if len(rows) > 12 else ''} ({sum(b - a + 1 for a, b in rows)} of {n})", flush=True)
    del dif
    desc = {}
    for w in ("out", "m"):
        d, perm, lnsum = lu_pivots(mats[w][0])
        desc[w] = (d, perm, lnsum)
        r = describe(d, perm, P, w)
        res[w] = r
        k = kern[w]
        check(f"lu64 D_{w}: float64 LU against the kernel's dd LU", lu64_ok(r, lnsum, k),
              f"pmin {r['pmin']:.6e} (kernel {k['pmin']:.6e}), pmax {r['pmax']:.6e} ({k['pmax']:.6e}), sum ln {lnsum:.6f} ({k['ln']:.6f})")
        print(f"  D_{w}: smallest |u_kk| {r['pmin']:.4e} at column k {r['kmin']} (original row {r['rowmin']}); largest {r['pmax']:.4e} at "
              f"k {r['kmax']} (row {r['rowmax']}); ratio {r['ratio']:.3e}", flush=True)
        print(f"        k < P ({r['shared']['n']}): min {r['shared']['min']:.4e} (k {r['shared']['argmin']}), max {r['shared']['max']:.4e} "
              f"(k {r['shared']['argmax']}), sum ln {r['shared']['sum_ln']:.6f}", flush=True)
        if r["own"]["n"]:
            print(f"        k >= P ({r['own']['n']}): min {r['own']['min']:.4e} (k {r['own']['argmin']}), max {r['own']['max']:.4e} "
                  f"(k {r['own']['argmax']}), sum ln {r['own']['sum_ln']:.6f}; own ratio {r['own']['min'] / r['own']['max']:.3e}", flush=True)
    dO, dM = desc["out"][0], desc["m"][0]
    check("prefix: pivots k < P bit-identical in the two matrices", P == 0 or np.array_equal(dO[:P], dM[:P]),
          f"{P} pivots; largest |difference| {float(np.abs(dO[:P] - dM[:P]).max()) if P else 0.0:.2e}")
    check(f"extremes, expect={opt['expect']}", extremes_ok(res, P, opt["expect"]),
          f"D_out k ({res['out']['kmin']}, {res['out']['kmax']}), D_m k ({res['m']['kmin']}, {res['m']['kmax']}), P {P}")
    gap = desc["out"][2] - desc["m"][2]
    own_gap = res["out"]["own"]["sum_ln"] - res["m"]["own"]["sum_ln"]
    print(f"ln|D_out| - ln|D_m|: {gap:.6f} in float64 (kernel {kern['out']['ln'] - kern['m']['ln']:.6f}); from k < P "
          f"{res['out']['shared']['sum_ln'] - res['m']['shared']['sum_ln']:.3e}, from k >= P {own_gap:.6f}", flush=True)
    json.dump(dict(state=os.path.basename(path), lam=lam, n=n, M=c.M, K=c.K, match_node=c.m, P=P, differing_cols=cols, differing_rows=rows, expect=opt["expect"],
                   kernel=kern, out=res["out"], mat=res["m"], gap_f64=gap, gap_own=own_gap, checks_failed=bad,
                   info=n_info), open(outp, "w"), indent=1)
    print(f"pivot_where: {'PASS' if not bad else 'FAIL'}")
    sys.exit(1 if bad else 0)


main()
