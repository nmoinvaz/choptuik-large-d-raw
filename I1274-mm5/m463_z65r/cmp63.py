#!/usr/bin/env python3
# m463: does the rough part of F(z; D) in D depend on z? Analysis of the stored residual vectors of z65r on the line
# D_j = D66 + j 2^-20 (m463_vectors: g_z, g_m<j>, g_p<j>) against z66's (m462_vectors: k0, f_m<j>, f_p<j>), no kernel.
#   cmp63.py report [--v65 DIR] [--v66 DIR]      the pipeline checks, the primary reading at j = 0, the control, the 35 centres
#   cmp63.py --selftest [--mutate=nodiff|noshift|nofloor|nobit|nopipe|plannone|planout]   the rules on planted data (no kernel)
# d6 is exact (every entry is an integer multiple of 2^-400, hi + lo; the stencil sum and the difference of two d6 are integers, one
# rounding at the end). to_int, to_float, d6 and identical are lscan.py's (m462, raw c727007d0) restricted to the four blocks.
# Exit codes of report: 0 ok (the verdict is printed, it is not an exit code), 3 pipeline (pipe does not read 1.380e-28, or pmut does
# not differ), 4 control fails, 5 missing or non-finite vector, 6 chk66 is not bit for bit m462's k0 or a d6 does not reproduce m462.
import sys, os, json, math, argparse
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser("~")
M, K = 320, 22
NTOT = 4 * M + 4 * M * K + 1
SCB = 400
SC = 2.0 ** SCB
SCI = 2 ** SCB
J = list(range(-20, 21))
C6 = [-1, 6, -15, 20, -15, 6, -1]
FIXED = ["n6.a", "n6.c", "n7.p", "n7.m"]
SAME_MAX, DIFF_MIN = 0.01, 0.5                    # relative difference of the d6 vectors of a block: <= 1% same, > 50% different
FLOOR = 1e-14                                      # both d6 2-norms of a block below this: no reading
PIPE65, PIPE_TOL = 1.380e-28, 2e-3
CENTRE = 0
MUT = ""


def blk(name):
    n, f = name[1:].split(".")
    o = 2 * M + 4 * M * int(n) + M * "pmac".index(f)
    return np.arange(o, o + M)


SEL = np.concatenate([blk(n) for n in FIXED])      # the four blocks, 1280 entries, in this order
BPOS = {n: slice(i * M, (i + 1) * M) for i, n in enumerate(FIXED)}


def to_int(fh, fl):
    fh, fl = np.asarray(fh, dtype=float), np.asarray(fl, dtype=float)
    if not np.isfinite(fh + fl).all(): raise ValueError("non-finite entry")
    return np.array([int(h * SC) + int(l * SC) for h, l in zip(fh.tolist(), fl.tolist())], dtype=object)


def to_float(a):
    return np.array([x / SCI for x in a], dtype=float)           # int / int is correctly rounded


def stencil(V, c):
    acc = None
    for t, coef in zip(range(-3, 4), C6):
        v = coef * V[c + t]
        acc = v if acc is None else acc + v
    return acc


def l2(x):
    return math.sqrt(math.fsum(float(v) ** 2 for v in x))


def compare(A, B):
    """A, B: exact integer d6 vectors (four blocks). Per block: norms, relative difference, cosine, norm ratio, reading"""
    out = {}
    for n, sl in BPOS.items():
        a, b = A[sl], B[sl]
        fa, fb = to_float(a), to_float(b)
        na, nb = l2(fa), l2(fb)
        nd = l2(to_float(a - b))
        if MUT == "nodiff": nd = abs(na - nb)               # mutation: compares the norms, not the vectors
        mx = max(na, nb)
        floor = mx < FLOOR and MUT != "nofloor"
        rel = None if mx == 0 else nd / mx
        dot = math.fsum(float(x) * float(y) for x, y in zip(fa, fb))
        out[n] = dict(norm_a=na, norm_b=nb, rel=rel, cos=None if na * nb == 0 else dot / (na * nb), ratio=None if nb == 0 else na / nb,
                      floor=floor)
    return out


def verdict(cmp_):
    r = [cmp_[n] for n in FIXED]
    if any(x["floor"] or x["rel"] is None for x in r): return "no reading"
    if all(x["rel"] <= SAME_MAX for x in r): return "N(D)"
    if all(x["rel"] > DIFF_MIN for x in r): return "z-dependent"
    return "between"


def identical(a, b):
    return bool(np.array_equal(a[0], b[0]) and (MUT == "nobit" or np.array_equal(a[1], b[1])))


def plan_control(a, b):
    """pmut against pipe (z65r at its own D, on W66r's plan and on its own): the override of the plan must change the vector, and only in
    the four blocks of the valley segment (the max-norm is the Delta entry, which the plan does not touch)"""
    diff = np.nonzero((np.asarray(a[0]) != np.asarray(b[0])) | (np.asarray(a[1]) != np.asarray(b[1])))[0]
    inside = np.isin(diff, SEL)
    some = len(diff) > 0 or MUT == "plannone"
    only = bool(inside.all()) or MUT == "planout"
    return dict(n_diff=int(len(diff)), n_outside=int((~inside).sum()), ok=bool(some and only))


def pipe_ok(F, ref=PIPE65):
    return True if MUT == "nopipe" else abs(F / ref - 1) < PIPE_TOL


def read_set(A, B, centre=CENTRE, shift=0):
    """z65r at centre + shift against z66 at centre"""
    if MUT == "noshift": shift = 0
    return compare(stencil(A, centre + shift), stencil(B, centre))


def centres_summary(A, B, cs, shift):
    res = [read_set(A, B, c, shift) for c in cs]
    cnt = {"N(D)": 0, "z-dependent": 0, "between": 0, "no reading": 0}
    for r in res: cnt[verdict(r)] += 1
    med = {n: float(np.median([r[n]["rel"] for r in res if r[n]["rel"] is not None])) for n in FIXED}
    mn = {n: float(min(r[n]["rel"] for r in res if r[n]["rel"] is not None)) for n in FIXED}
    return cnt, med, mn


def jname65(j): return "g_z" if j == 0 else f"g_{'m' if j < 0 else 'p'}{abs(j)}"
def jname66(j): return "k0" if j == 0 else f"f_{'m' if j < 0 else 'p'}{abs(j)}"


def load_full(d, name):
    z = np.load(os.path.join(d, name + ".npz"))
    return z["fh"], z["fl"]


def load_sel(d, name):
    fh, fl = load_full(d, name)
    return to_int(fh[SEL], fl[SEL])


def fmt(x): return "n/a" if x is None else f"{x:.4g}"


def report(v65, v66, outpath):
    out, rc = {}, 0
    need = [(v65, "pipe"), (v65, "pmut"), (v65, "chk66"), (v66, "k0")]
    gone = [n for d, n in need if not os.path.exists(os.path.join(d, n + ".npz"))]
    if gone:
        print("missing vectors:", gone)
        return 5
    # pipeline checks
    F = float(np.abs(np.asarray(load_full(v65, "pipe")[0]) + np.asarray(load_full(v65, "pipe")[1])).max())
    ok = pipe_ok(F)
    print(f"pipeline check: |F(z65r; D 3.008875) on its own plan| = {F:.4e}, expected {PIPE65:.3e} within {PIPE_TOL:g} relative: "
          f"{'ok' if ok else 'FAILED, stop'}")
    out["pipe"] = dict(F=F, ok=ok)
    if not ok: rc = 3
    pc = plan_control(load_full(v65, "pipe"), load_full(v65, "pmut"))
    Fm = float(np.abs(np.asarray(load_full(v65, "pmut")[0]) + np.asarray(load_full(v65, "pmut")[1])).max())
    print(f"plan control: pmut (z65r at its D on W66r's plan, max-norm of F {Fm:.4e}) differs from pipe in {pc['n_diff']} entries, "
          f"{pc['n_outside']} outside n6.a, n6.c, n7.p, n7.m: {'ok' if pc['ok'] else 'FAILED, the plan override is not what it should be'}")
    out["pmut"] = dict(F=Fm, **pc)
    if not pc["ok"]: rc = 3
    # the bit check of the path: z66 through this code against m462's k0
    a, b = load_full(v65, "chk66"), load_full(v66, "k0")
    bit = identical(a, b)
    print(f"chk66 (z66 at D66 through the m463 path) against m462's k0: {'bit for bit equal' if bit else 'DIFFERENT, stop'}")
    out["chk66_bit"] = bit
    if not bit: rc = 6
    # vectors
    A, B, miss = {}, {}, []
    for j in J:
        for d, nm, D in ((v65, jname65(j), A), (v66, jname66(j), B)):
            try: D[j] = load_sel(d, nm)
            except (FileNotFoundError, ValueError) as e: miss.append((nm, str(e)[:60]))
    if miss:
        print("missing or non-finite vectors:", miss)
        return 5
    # reproduce m462's z66 d6 norms at the centre (same arithmetic, so equal)
    try:
        r462 = json.load(open(HERE + "/../m462_linescan/results.json"))
        for n in FIXED:
            mine = l2(to_float(stencil(B, CENTRE)[BPOS[n]]))
            ref = r462["blocks"][n]["l2"][0]
            eq = mine == ref
            print(f"  z66 d6 2-norm at j=0, {n}: {mine:.6e} vs m462 results.json {ref:.6e}: {'equal' if eq else 'DIFFERENT'}")
            if not eq: rc = 6
    except FileNotFoundError:
        print("  m462 results.json not found: the z66 d6 norms are not cross-checked")
    # primary reading
    prim = read_set(A, B, CENTRE, 0)
    print(f"\nprimary: d6 at stride 1 about j = {CENTRE}, z65r against z66 (rule: all four <= {SAME_MAX:g} N(D); all four > {DIFF_MIN:g} z-dependent)")
    print(f"  {'block':5s} {'|d6 z65r|':>11s} {'|d6 z66|':>11s} {'rel diff':>10s} {'cosine':>10s} {'norm ratio':>10s}")
    for n in FIXED:
        r = prim[n]
        print(f"  {n:5s} {r['norm_a']:11.4e} {r['norm_b']:11.4e} {fmt(r['rel']):>10s} {fmt(r['cos']):>10s} {fmt(r['ratio']):>10s}"
              f"{'  (floor)' if r['floor'] else ''}")
    v = verdict(prim)
    print(f"  VERDICT: {v}")
    out["primary"] = dict(blocks=prim, verdict=v)
    # control: z65r one step along against z66
    ctl = read_set(A, B, CENTRE, 1)
    cok = all((ctl[n]["rel"] is not None and ctl[n]["rel"] > DIFF_MIN) for n in FIXED)
    print(f"\ncontrol: z65r at j = {CENTRE + 1} against z66 at j = {CENTRE} (must differ by > {DIFF_MIN:g} in each of the four blocks)")
    for n in FIXED:
        r = ctl[n]
        print(f"  {n:5s} {r['norm_a']:11.4e} {r['norm_b']:11.4e} {fmt(r['rel']):>10s} {fmt(r['cos']):>10s}")
    print(f"  CONTROL: {'ok' if cok else 'FAILED: the agreement above says nothing, stop'}")
    out["control"] = dict(blocks=ctl, ok=cok)
    if not cok: rc = 4 if rc == 0 else rc
    # supplementary: all centres
    cs = list(range(-17, 18))
    cnt, med, mn = centres_summary(A, B, cs, 0)
    print(f"\nsupplementary, same centre, {len(cs)} centres j = -17..17: readings {cnt}")
    print("  rel diff median / min by block: " + "  ".join(f"{n} {med[n]:.3g} / {mn[n]:.3g}" for n in FIXED))
    cc = list(range(-17, 17))
    cntc, medc, mnc = centres_summary(A, B, cc, 1)
    print(f"supplementary control, z65r at c+1 against z66 at c, {len(cc)} centres: readings {cntc}")
    print("  rel diff median / min by block: " + "  ".join(f"{n} {medc[n]:.3g} / {mnc[n]:.3g}" for n in FIXED))
    out["centres"] = dict(same=dict(counts=cnt, median=med, min=mn), shifted=dict(counts=cntc, median=medc, min=mnc))
    json.dump(out, open(outpath, "w"), indent=1)
    return rc


# ---- selftest -----------------------------------------------------------------------------------------------------------------------------

def exact_pair(vals):
    hi = np.array([float(v) for v in vals])
    return hi, np.zeros_like(hi)


def synth(rng, kind):
    """planted A (z65r), B (z66): dicts j -> integer vectors of the four blocks"""
    n = 4 * M
    prof = 10.0 ** rng.uniform(-8, -5, n)                       # a per-entry amplitude profile
    c65, c66 = [rng.standard_normal(n) * 1e-3 for _ in range(6)], None
    c66 = [c * (1 + 1e-2 * rng.standard_normal(n)) for c in c65]  # smooth parts that differ by about 1%
    shared = {j: rng.standard_normal(n) * prof for j in J}
    own65 = {j: rng.standard_normal(n) * prof for j in J}
    own66 = {j: rng.standard_normal(n) * prof for j in J}
    block = np.repeat(np.arange(4), M)
    A, B = {}, {}
    for j in J:
        s65 = sum(c * (j * 1e-6) ** p for p, c in enumerate(c65))
        s66 = sum(c * (j * 1e-6) ** p for p, c in enumerate(c66))
        if kind == "same": r65, r66 = shared[j], shared[j]
        elif kind == "diff": r65, r66 = own65[j], own66[j]
        elif kind == "between": r65, r66 = shared[j] + 0.4 * own65[j], shared[j]
        elif kind == "mixed": r65, r66 = np.where(block < 3, shared[j], own65[j]), np.where(block < 3, shared[j], own66[j])
        elif kind == "pct0.5": r65, r66 = shared[j] + 0.005 * own65[j], shared[j]
        elif kind == "pct2": r65, r66 = shared[j] + 0.02 * own65[j], shared[j]
        elif kind == "none": r65, r66 = 0 * shared[j], 0 * shared[j]
        else: raise ValueError(kind)
        A[j] = to_int(*exact_pair(s65 + r65)); B[j] = to_int(*exact_pair(s66 + r66))
    return A, B


def selftest(mutate):
    global MUT
    MUT = mutate
    rng = np.random.default_rng(463)
    bad = []

    def chk(name, ok, text):
        print(f"selftest {name}: {text}: {'ok' if ok else 'FAIL'}")
        if not ok: bad.append(name)
    # exactness: a quintic in j with integer coefficients has d6 = 0 exactly; a planted spike of 1e-6 at j = +2 gives 6e-6 exactly
    V = {j: np.array([int(3 * j ** 5 - 2 * j ** 3 + 7 * j - 4) * 2 ** 300 + 5 * 2 ** 300] * 4, dtype=object) for j in J}
    chk("exact_zero", all(x == 0 for x in stencil(V, 0)), "d6 of an integer quintic is exactly 0")
    sp = {j: to_int(*exact_pair(np.zeros(3))) for j in J}
    sp[2] = to_int(*exact_pair(np.array([1e-6, 0.0, 0.0])))
    d = to_float(stencil(sp, 0))
    chk("spike", d[0] == 6 * 1e-6 and d[1] == 0, f"planted 1e-6 at j=+2 reads d6 = {d[0]:.17g} (6e-6 to the bit)")
    # the rule on planted data
    exp = {"same": "N(D)", "diff": "z-dependent", "between": "between", "mixed": "between", "pct0.5": "N(D)", "pct2": "between",
           "none": "no reading"}
    for kind, want in exp.items():
        A, B = synth(rng, kind)
        got = verdict(read_set(A, B, CENTRE, 0))
        chk(f"verdict_{kind}", got == want, f"planted '{kind}' reads {got!r}, expected {want!r}")
    # the control: on planted shared rough noise, z65r at c+1 against z66 at c must differ in every block
    A, B = synth(rng, "same")
    ctl = read_set(A, B, CENTRE, 1)
    chk("control_fires", all(ctl[n]["rel"] > DIFF_MIN for n in FIXED), "planted shared noise: the one-step shift reads > 50% in all four blocks (rel "
        + ", ".join(f"{ctl[n]['rel']:.2f}" for n in FIXED) + ")")
    cnt, med, mn = centres_summary(A, B, list(range(-17, 18)), 0)
    chk("centres_same", cnt["N(D)"] == 35, f"planted shared noise at 35 centres: {cnt}")
    # the pipeline check
    h0 = rng.standard_normal(NTOT); l0 = h0 * 1e-17
    h1 = h0.copy(); h1[SEL[5]] += 1e-3; h1[SEL[900]] -= 2e-3
    chk("plan_pass", plan_control((h0, l0), (h1, l0))["ok"], "a change confined to the four blocks passes")
    chk("plan_nothing", not plan_control((h0, l0), (h0.copy(), l0.copy()))["ok"], "no change at all (the override did nothing) fails")
    h2 = h0.copy(); h2[7] += 1e-3
    chk("plan_outside", not plan_control((h0, l0), (h2, l0))["ok"], "a change outside the four blocks (entry 7) fails")
    chk("pipe_pass", pipe_ok(1.3801e-28), "1.3801e-28 passes")
    chk("pipe_fires", not pipe_ok(1.40e-28), "1.40e-28 (1.4% off) fails")
    # the bit check: the same hi, lo differing in one ulp of lo
    h = rng.standard_normal(50); l = h * 1e-17
    l2_ = l.copy(); l2_[7] = np.nextafter(l2_[7], 1)
    chk("bit_fires", not identical((h, l), (h, l2_)) and identical((h, l), (h.copy(), l.copy())), "a one-ulp difference of lo is seen, equal vectors pass")
    print("selftest result:", "all ok" if not bad else f"FAILED: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutate", default="")
    ap.add_argument("--v65", default=HOME + "/Source/i1274-scratch/m463_vectors")
    ap.add_argument("--v66", default=HOME + "/Source/i1274-scratch/m462_vectors")
    ap.add_argument("--out", default=os.path.join(HERE, "results.json"))
    a = ap.parse_args()
    if a.selftest: sys.exit(selftest(a.mutate))
    if a.cmd == "report": sys.exit(report(a.v65, a.v66, a.out))
    ap.error("report or --selftest")
