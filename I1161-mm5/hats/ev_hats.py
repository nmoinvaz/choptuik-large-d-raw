#!/usr/bin/env python3
"""ev_hats.py: expected saving, in hours, of starting D 100000's h15 (and h17) from the hats, #1161, t5's gate 4.

Usage (stdlib only):
    python3 ev_hats.py [--selftest] [--mutate=rice|ev|rho|f] [--rls RLS_LOG] [--rehearsal DIR] [--scale 5.39] [--csv CSV]

Every saving is against the plain tail (the patch start, h15 and h17 both stepping), in hours at D 100000.

Model, fixed before the rehearsal result:
  cost    D 50000's measured seconds per stage (the tail's rls.log) times `scale` (the ratio of h13 outer 0 at D 100000,
          54.8 h, to D 50000's 36.6 ks; a ratio across two machines and thread counts, so crude).
  R       the re-converge, measured on the D 50000 rehearsal (run.log: end of step 2 to end of step 4), in the units of the cost
          table: times f, the old tail's seconds over the rehearsal's for the same operation (h15's two inner NK steps, 12 and 13
          products in both runs: 13824.1 s against 7376.6 s, f = 1.87), then times `scale`. The rehearsal ran on a less loaded
          machine; without f, R is 1.87 times too small against G15 (the first version of this script made that error).
  P15     P(h15's start error is below the step threshold, 2.05e-8 = 7.9 eps). The held-out errors of k 15 in
          units of the eps each had stated (CSV truth_err/eps, and the D 32000 prediction) are taken as log-normal; P is the
          Student-t predictive probability of a ratio below threshold/eps (n-1 degrees of freedom, scale s sqrt(1+1/n)).
  q, L    q = P(the re-converge does not converge or fails its gate at D 100000); L = hours lost then: the work spent before
          the plain restart. L is R (the failure is found at the end) or the 6-iteration cap of hats_reconverge (--it_in 6).
  P17     h17 skips its step when the start error e satisfies G17 |c17| |e| + carry <= B. The hat's error is a 2-D Gaussian,
          rms length kappa eps (kappa 1, 0.3, 0.1: no held-out check exists for k 17); the patch's error is the hat's plus
          the offset d (the CSV's patch_vs_hat, 1.27 eps). G17 = 7.3e-8 is derived from the posted table, not measured, so the
          threshold is also taken at G17 x 0.5 and x 2. The carry of a clean h15 is taken as 0.03 B.
  A       hats for h15 only (h17 starts from the patch).   B   hats for h15 and h17.
  The h19-h23 chain, the restart's few minutes and any h13 outer beyond the boundary are not priced.

Section 5 reads the rehearsal's step 5 (stage15/release_ls.jsonl, score_release.log) after the fact: the stage's pending dDelta at
outer 0 was 2.53e-26, rho = 2.69 times the refit's linear model G |c| e (README of the rehearsal, 5c). Two readings of that one
point are run as scenarios: A, an additive part c0 = |dDelta| - model (the step threshold falls to (B - c0)/(G |c|)); B, a larger
G at small error (the threshold falls to BE15 / rho, and G17 is taken rho times larger). Both carry the measured pending 0.25 B
into h17 in place of 0.03 B. Neither reading was written before the run.
"""
import argparse
import csv
import json
import math
import os
import random
import re
import sys
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
B = 1e-25                      # --ddelta, the cap on a pending
BE15 = 2.05e-8                 # break-even start error of h15 (I1161-mac/outers_saved.log, step 3)
G17 = 7.3e-8                   # derived from the posted 0.58 B at eps = 8.18e-7 (not measured)
C17 = 9.78752e-13              # |c17|, from the hat table
CARRY = 0.03                   # h15's carried pending as a fraction of B when h15 is clean
IT_CAP = 6                     # hats_reconverge --it_in default
BOUNDARY = datetime(2026, 12, 6, 22, 9)  # h13's end, UTC
MUT = None

# What the posted cost table said (comment 7435035092 and the table of 2026-12-05): the parse of rls.log must agree.
POSTED_KS = {"h15": 37.1, "h17": 69.0, "h19-23": 42.0, "h15 target": 11.9, "h17 target": 25.0}


def t_cdf(x, nu):
    """Student-t cdf by Simpson on the density."""
    c = math.exp(math.lgamma((nu + 1) / 2) - math.lgamma(nu / 2)) / math.sqrt(nu * math.pi)
    n = 20000
    h = abs(x) / n
    f = lambda t: c * (1 + t * t / nu) ** (-(nu + 1) / 2)
    s = f(0) + f(abs(x)) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
    a = s * h / 3
    return 0.5 + math.copysign(a, x)


def p_below(ratios, thr):
    """Student-t predictive P(ratio <= thr) with log-normal ratios."""
    ls = [math.log(r) for r in ratios]
    n = len(ls)
    m = sum(ls) / n
    s = math.sqrt(sum((v - m) ** 2 for v in ls) / (n - 1))
    return t_cdf((math.log(thr) - m) / (s * math.sqrt(1 + 1 / n)), n - 1)


def i0e(x):
    """exp(-x) I0(x)."""
    if x < 30:
        t, s, q = 1.0, 1.0, x * x / 4
        for k in range(1, 200):
            t *= q / (k * k)
            s += t
            if t < 1e-17 * s:
                break
        return s * math.exp(-x)
    return (1 + 1 / (8 * x) + 9 / (128 * x * x) + 225 / (3072 * x ** 3) + 11025 / (98304 * x ** 4)) / math.sqrt(2 * math.pi * x)


def rice_cdf(T, d, sig):
    """P(|d + e| <= T), e a 2-D Gaussian with per-component sd sig (Simpson on the Rice density)."""
    n = 4000
    h = T / n
    pw = 1 if MUT == "rice" else 2  # the planted fault: a wrong power of sigma in the density

    def f(r):
        if r == 0:
            return 0.0
        return r / sig ** pw * math.exp(-(r - d) ** 2 / (2 * sig * sig)) * i0e(r * d / (sig * sig))
    s = f(0) + f(T) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
    return s * h / 3


def parse_rls(path):
    """Seconds per stage from the D 50000 tail's rls.log."""
    L = open(path).read().splitlines()

    def first(pat):
        for ln in L:
            m = re.search(pat, ln)
            if m:
                return float(m.group(1))
        raise SystemExit("no match in %s: %s" % (path, pat))
    out = {}
    for k in (15, 17):
        tgt = first(r"^\s+h%d outer 0: target \|F\| \S+, harmonic-%d step \S+ \((\d+) s\)$" % (k, k))
        o0 = first(r"^\s+h%d outer 0: target \|F\| \S+ -> \S+, harmonic-%d step .*\(([\d.]+) s\)$" % (k, k))
        o1 = first(r"^\s+h%d outer 1: target \|F\| \S+, harmonic-%d step \S+ \((\d+) s\)$" % (k, k))
        out["h%d target" % k] = tgt
        out["h%d" % k] = o0 + o1
    out["h19-23"] = sum(first(r"^\s+h%d outer 0: target \|F\| \S+, harmonic-%d step \S+ \((\d+) s\)$" % (k, k)) for k in (19, 21, 23))
    return out


def parse_f(old_rls, reconv_log):
    """f = old tail seconds / rehearsal seconds over the same operation: h15's inner NK steps (the products must match)."""
    old = [(int(m.group(2)), float(m.group(3))) for m in re.finditer(
        r"nk h15 outer 0 lam 1 inner it (\d): .*?(\d+) products, .*, ([\d.]+) s$", open(old_rls).read(), re.M)]
    new = [(int(m.group(2)), float(m.group(3))) for m in re.finditer(
        r"nk hats h15 held re-converge it (\d): .*?(\d+) products, .*, ([\d.]+) s$", open(reconv_log).read(), re.M)]
    if not old or [p for p, _ in old] != [p for p, _ in new]:
        raise SystemExit("the old inner steps %s and the re-converge's %s are not the same operation (products differ)" % (old, new))
    return sum(t for _, t in old) / sum(t for _, t in new), old, new


def parse_rehearsal(d):
    """(R50 seconds, steps, provisional) from the rehearsal's run.log."""
    ts = {}
    for ln in open(os.path.join(d, "run.log")):
        m = re.match(r"^(\d) .* (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)$", ln.rstrip("\n"))
        if m:
            ts[m.group(1)] = (datetime.strptime(m.group(2), "%Y-%m-%d %H:%M:%S"), ln)
    steps = None
    if "3" in ts:
        m = re.search(r"in (\d+) steps", ts["3"][1])
        steps = int(m.group(1)) if m else None
    if "2" in ts and "4" in ts:
        return (ts["4"][0] - ts["2"][0]).total_seconds(), steps, False
    # provisional: three iterations of the first one's time, and a gate of the step-2 resid's duration
    m = re.search(r"it 0: .* ([\d.]+) s$", open(os.path.join(d, "reconverge.log")).read(), re.M)
    t_it = float(m.group(1)) if m else 3530.5
    gate = (ts["2"][0] - ts["1"][0]).total_seconds() if "1" in ts and "2" in ts else 264.0
    return 3 * t_it + gate, steps, True


def parse_step5(d, score_log):
    """The rehearsal's step 5: (|dDelta| at outer 0, G15 at D 50000, |c| sqrt(n), released-vs-k* error), or None before it ends."""
    jl, sl = os.path.join(d, "stage15", "release_ls.jsonl"), os.path.join(d, "score_release.log")
    if not (os.path.exists(jl) and os.path.exists(sl)):
        return None
    rec = json.loads(open(jl).readline())
    if not (rec["harm"] == 15 and rec["outer"] == 0 and rec.get("done")):
        return None
    t = open(sl).read()
    g = float(re.search(r"G_15 \(D 50000\) (\S+): model", open(score_log).read()).group(1))
    c = float(re.search(r"\|c\| sqrt\(n\) (\S+),", t).group(1))
    e = float(re.search(r"released vs k\*\s+(\S+)", t).group(1))
    return abs(rec["dDelta_full"]), g, c, e


def rows(csvp):
    with open(csvp) as f:
        return list(csv.DictReader(f))


def ratios_k15(csvp, score_log):
    r = {}
    for row in rows(csvp):
        if row["k"] == "15" and row["truth_err"]:
            r["%s D %s" % (row["kind"], row["target_D"])] = float(row["truth_err"]) / float(row["eps"])
    m = re.search(r"prediction error \S+ = ([\d.]+) eps", open(score_log).read())
    r["D 32000 released-state prediction"] = float(m.group(1))
    return r


def ev_A(R, L, G15, G17h, P15, P17p, q):
    """Expected saving of the hats at h15 (plus the patch's chance at h17)."""
    return -q * L + (1 - q) * (-R + P15 * (G15 + P17p * G17h))


def ev_B(R, L, G15, G17h, P15, P17h, q):
    return -q * L + (1 - q) * (-R + P15 * (G15 + P17h * G17h))


def p17(kappa, d_eps, eps17, gfac, c17=C17, carry=None):
    """(P hat skips h17, P patch skips h17) at the step threshold for G17 x gfac, in units of eps17."""
    thr = (B * (1 - (CARRY if carry is None else carry)) / (G17 * gfac * c17)) / eps17
    sig = kappa / math.sqrt(2)
    return rice_cdf(thr, 0.0, sig), rice_cdf(thr, d_eps, sig), thr


def selftest(args):
    bad = 0

    def chk(name, ok):
        nonlocal bad
        print(("ok    " if ok else "FAIL  ") + name)
        bad += 0 if ok else 1
    chk("Rice with offset 0 equals the Rayleigh closed form (1e-9)",
        abs(rice_cdf(1.7, 0.0, 0.9) - (1 - math.exp(-1.7 ** 2 / (2 * 0.81)))) < 1e-9)
    rng = random.Random(1)
    n = 200000
    mc = sum(1 for _ in range(n) if math.hypot(1.27 + rng.gauss(0, 0.7071), rng.gauss(0, 0.7071)) <= 1.71) / n
    chk("Rice with offset 1.27 equals a Monte Carlo of 200000 draws (5e-3): %.4f vs %.4f" % (rice_cdf(1.71, 1.27, 0.7071), mc),
        abs(rice_cdf(1.71, 1.27, 0.7071) - mc) < 5e-3)
    chk("Student-t cdf, 2 dof, equals its closed form (1e-8)", abs(t_cdf(1.3, 2) - (0.5 + 1.3 / (2 * math.sqrt(2 + 1.69)))) < 1e-8)
    chk("Student-t cdf, 1 dof, equals the Cauchy arctan (1e-8)", abs(t_cdf(0.8, 1) - (0.5 + math.atan(0.8) / math.pi)) < 1e-8)
    R, G15 = 15.0, 37.7
    chk("h15's expected saving at q 0 and P = R/G15 is zero (1e-12)", abs(ev_A(R, R, G15, 65.9, R / G15, 0.0, 0.0)) < 1e-12)
    v_ = -R + 0.9 * G15
    chk("EV is zero at q* = v / (L + v) (1e-12)", abs(ev_A(R, 40.0, G15, 0.0, 0.9, 0.0, v_ / (40.0 + v_))) < 1e-12)
    chk("a certain failure (q 1) costs exactly L", abs(ev_A(R, 7.0, G15, 65.9, 0.99, 0.5, 1.0) + 7.0) < 1e-12)
    ph, pp, _ = p17(0.3, 1.27, 8.17969e-7, 1.0)
    chk("the hat is at least as likely to skip h17 as the patch (Anderson's inequality): %.4f >= %.4f" % (ph, pp), ph >= pp - 1e-12)
    chk("the cost parse agrees with the posted table (0.05 ks)",
        all(abs(args["ks"][k] / 1000 - v) < 0.05 for k, v in POSTED_KS.items()))
    chk("the savings agree with the posted table: h15 %.1f (37.7), h17 %.1f (65.9), baseline %.1f (222) h" % (args["G15"], args["G17h"], args["base"]),
        abs(args["G15"] - 37.7) < 0.1 and abs(args["G17h"] - 65.9) < 0.1 and abs(args["base"] - 222) < 1)
    chk("f, the old tail's seconds over the rehearsal's for h15's inner NK steps, is 1.87 (1.7 to 2.1): %.3f" % args["f"], 1.7 < args["f"] < 2.1)
    sc = args.get("scen")
    if sc:
        chk("rho, the measured pending over G |c| e, is 2.69 (2.5 to 2.9): %.2f" % args["rho"], 2.5 < args["rho"] < 2.9)
        chk("the readings lower the step threshold in order, B < A < posted: %.2f < %.2f < %.2f eps" % (sc[2][1], sc[1][1], sc[0][1]),
            sc[2][1] < sc[1][1] < sc[0][1])
        chk("each reading's P15 is below the posted one", sc[2][2] < sc[1][2] < sc[0][2])
    print("selftest: %d FAIL" % bad)
    return bad


def main():
    global MUT
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutate", choices=["rice", "ev", "rho", "f"])
    ap.add_argument("--rls", default=os.path.join(HERE, "..", "..", "I1098-mm5", "ladder", "D50000", "tail", "rls.log"))
    ap.add_argument("--rehearsal", default=os.path.join(HERE, "..", "rehearsal_D50000"))
    ap.add_argument("--csv", default=os.path.join(HERE, "..", "refit_d100000.csv"))
    ap.add_argument("--score_log", default=os.path.join(HERE, "..", "score_h15_D32000.log"))
    ap.add_argument("--scale", type=float, default=5.39)
    a = ap.parse_args()
    MUT = a.mutate
    ks = parse_rls(a.rls)
    hr = lambda s: s * a.scale / 3600
    plain15, tgt15, plain17, tgt17, rest = hr(ks["h15"]), hr(ks["h15 target"]), hr(ks["h17"]), hr(ks["h17 target"]), hr(ks["h19-23"])
    G15, G17h = plain15 - tgt15, plain17 - tgt17
    if MUT == "ev":
        G15 = -G15  # the planted fault: the saving enters with the wrong sign
    base = plain15 + plain17 + rest
    R50, nit, prov = parse_rehearsal(a.rehearsal)
    f, fold, fnew = parse_f(a.rls, os.path.join(a.rehearsal, "reconverge.log"))
    if MUT == "f":
        f = 1.0  # the planted fault: the rehearsal's seconds taken as the cost table's (the first version's error)
    R = hr(R50 * f)
    Lcap = R * IT_CAP / nit if nit else R * 2
    csvr = {(r["kind"], r["k"]): r for r in rows(a.csv)}
    eps15, eps17 = float(csvr[("far", "15")]["eps"]), float(csvr[("far", "17")]["eps"])
    d17 = float(csvr[("far", "17")]["patch_vs_hat"]) / eps17
    ratios = ratios_k15(a.csv, a.score_log)
    ho = [v for k, v in ratios.items() if not k.startswith("retro")]
    thr15 = BE15 / eps15
    P15 = {"3 held-out ratios": p_below(ho, thr15), "4, retro included": p_below(list(ratios.values()), thr15)}
    s5 = parse_step5(a.rehearsal, a.score_log)
    scen, rho = None, None
    if s5:
        dd, g50, c50, e50 = s5
        model = g50 * c50 * e50
        rho = dd / model
        if MUT == "rho":
            rho = 1 / rho  # the planted fault: the ratio upside down
        c0 = dd - model
        carry5 = dd / B
        # (name, threshold in eps, P15 of the 3 held-out ratios, carry into h17 as a fraction of B, G17 factor)
        scen = [("posted: linear G, carry 0.03 B", thr15, P15["3 held-out ratios"], CARRY, 1.0)]
        for nm, thr, gf in (("A: additive part c0 = %.2e" % c0, thr15 * (B - c0) / B, 1.0), ("B: G larger by rho = %.2f" % rho, thr15 / rho, rho)):
            scen.append((nm, thr, p_below(ho, thr), carry5, gf))
    if a.selftest:
        sys.exit(1 if selftest({"ks": ks, "G15": G15, "G17h": G17h, "base": base, "rho": rho, "scen": scen, "f": f}) else 0)
    print("EV of the hats at D 100000 (ev_hats.py; hours against the plain tail)\n")
    print("Inputs, each from a file:")
    print("  cost scale %.2f (D 100000's h13 outer 0 over D 50000's; crude, two machines)" % a.scale)
    print("  D 50000 tail seconds (%s):" % os.path.relpath(a.rls, os.path.join(HERE, "..", "..")))
    for k, v in ks.items():
        print("    %-11s %8.0f s = %5.1f ks  ->  %6.1f h at D 100000" % (k, v, v / 1000, hr(v)))
    print("  baseline after h13: %.1f h, end %s UTC if h13 ends %s" % (
        base, (BOUNDARY + timedelta(hours=base)).strftime("%m-%d %H:%M"), BOUNDARY.strftime("%m-%d %H:%M")))
    print("  h15 saving if no step: %.1f h; h17 saving if no step: %.1f h" % (G15, G17h))
    print("  f = %.3f: h15's inner NK steps, products %s, took %s s in the old tail and %s s in the rehearsal" % (
        f, "+".join(str(p_) for p_, _ in fold), "+".join("%.1f" % t_ for _, t_ in fold), "+".join("%.1f" % t_ for _, t_ in fnew)))
    print("  R, the re-converge: rehearsal %.0f s (%s%s) x f %.3f x %.2f = %.1f h (without f: %.1f h); cap of %d iterations %.1f h" % (
        R50, "%d NK steps, " % nit if nit else "", "PROVISIONAL: step 4 not yet ended" if prov else "measured", f, a.scale, R, hr(R50), IT_CAP, Lcap))
    print("  k 15 held-out error / its stated eps: " + ", ".join("%s %.3f" % (k, v) for k, v in ratios.items()))
    print("  step threshold 15: %.3e = %.2f eps (eps %.3e); worst held-out ratio %.3f -> threshold is %.0f x worst" % (
        BE15, thr15, eps15, max(ratios.values()), thr15 / max(ratios.values())))
    print("  P15 (hat error under the threshold): " + "; ".join("%s %.3f" % kv for kv in P15.items()))
    print("  h17: eps %.3e, patch offset %.2f eps, G17 %.1e (derived), |c17| %.3e, carry %.2f B\n" % (eps17, d17, G17, C17, CARRY))

    print("1. The cases (hours against the plain tail; R counted)")
    print("| strategy | success | h15 hat misses | re-converge fails |")
    print("|---|---|---|---|")
    print("| h15 alone, h17 steps | %+.1f | %+.1f | %+.1f to %+.1f |" % (G15 - R, -R, -R, -Lcap))
    print("| h15 alone, h17 skips on the patch | %+.1f | %+.1f | %+.1f to %+.1f |" % (G15 + G17h - R, -R, -R, -Lcap))
    print("| h15 + h17, h17 skips on the hat | %+.1f | %+.1f | %+.1f to %+.1f |" % (G15 + G17h - R, -R, -R, -Lcap))
    print("| h15 + h17, h17's hat misses (steps) | %+.1f | %+.1f | %+.1f to %+.1f |" % (G15 - R, -R, -R, -Lcap))
    print("\n   success column: h15 releases at outer 0 with no step. Misses cost the re-converge: the stage then steps as the plain one.\n")

    print("2. h15 alone, expected saving (h17 steps, as on the plain tail): EV = (1-q)(P15 G15 - R) - q L")
    print("| P15 | q 0 | q 0.1, L=R | q 0.1, L=cap | q 0.2, L=R | q 0.2, L=cap |")
    print("|---|---|---|---|---|---|")
    pl = [("t, 3 held-out", P15["3 held-out ratios"]), ("t, 4 incl. retro", P15["4, retro included"]), ("0.90", 0.90), ("0.80", 0.80), ("0.60", 0.60)]
    for nm, p in pl:
        cells = [ev_A(R, R, G15, 0, p, 0, 0.0)] + [ev_A(R, L, G15, 0, p, 0, q) for q in (0.1, 0.2) for L in (R, Lcap)]
        print("| %s %.3f | " % (nm, p) + " | ".join("%+.1f" % c for c in cells) + " |")
    print("   break-even P15 = R/G15 = %.3f at q 0; at q 0.2, L=cap: %.3f" % (R / G15, (R + 0.2 * Lcap / 0.8) / G15))
    v15 = -R + P15["3 held-out ratios"] * G15  # value if the re-converge works, h17 stepping; EV = 0 at q = v / (L + v)
    print("   break-even failure probability q* of the re-converge (P15 %.3f): %.3f if a failure costs R, %.3f if it runs to the cap" % (
        P15["3 held-out ratios"], v15 / (R + v15), v15 / (Lcap + v15)))

    print("\n3. h17: P(h17 skips) at its step threshold; hat vs patch (rice model: error rms kappa x eps, patch = hat + offset)")
    print("| kappa | G17 x | threshold (eps) | P hat | P patch | dP | h17 hat adds (h) at P15 %.2f |" % P15["3 held-out ratios"])
    print("|---|---|---|---|---|---|---|")
    dps = {}
    for kap in (1.0, 0.3, 0.1):
        for gf in (0.5, 1.0, 2.0):
            ph, pp, thr = p17(kap, d17, eps17, gf)
            dps[(kap, gf)] = ph - pp
            print("| %.1f | %.1f | %.2f | %.3f | %.3f | %+.3f | %+.1f |" % (kap, gf, thr, ph, pp, ph - pp, P15["3 held-out ratios"] * (ph - pp) * G17h))
    print("   h17's hat is not rehearsed (the rehearsal patches k 15 only) and k 17 has no held-out check at its own distance.")

    print("\n4. h15 + h17 expected saving, P15 = %.3f, q 0.1, L=cap (EV A = h15 alone with the patch's chance at h17; EV B = both hats)" % P15["3 held-out ratios"])
    print("| kappa | G17 x | EV A | EV B | B - A | extra failure probability that cancels B - A |")
    print("|---|---|---|---|---|---|")
    p15 = P15["3 held-out ratios"]
    for kap in (1.0, 0.3, 0.1):
        for gf in (0.5, 1.0, 2.0):
            ph, pp, _ = p17(kap, d17, eps17, gf)
            ea, eb = ev_A(R, Lcap, G15, G17h, p15, pp, 0.1), ev_B(R, Lcap, G15, G17h, p15, ph, 0.1)
            vb = -R + p15 * (G15 + ph * G17h)  # B's value if the re-converge works; each extra unit of q costs Lcap + vb
            print("| %.1f | %.1f | %+.1f | %+.1f | %+.1f | %.3f |" % (kap, gf, ea, eb, eb - ea, (eb - ea) / (Lcap + vb)))

    worst_ea = min(ev_A(R, L, G15, G17h, P15[k], p17(kap, d17, eps17, gf)[1], q)
                   for k in P15 for L in (R, Lcap) for q in (0.0, 0.1, 0.2) for kap in (1.0, 0.3, 0.1) for gf in (0.5, 1.0, 2.0))
    worst_h15 = min(ev_A(R, L, G15, 0.0, P15[k], 0.0, q) for k in P15 for L in (R, Lcap) for q in (0.0, 0.1, 0.2))
    worst_eb = min(ev_B(R, L, G15, G17h, P15[k], p17(kap, d17, eps17, gf)[0], q)
                   for k in P15 for L in (R, Lcap) for q in (0.0, 0.1, 0.2) for kap in (1.0, 0.3, 0.1) for gf in (0.5, 1.0, 2.0))
    ph, pp, _ = p17(0.3, d17, eps17, 1.0)
    cen_a, cen_b = ev_A(R, Lcap, G15, G17h, p15, pp, 0.1), ev_B(R, Lcap, G15, G17h, p15, ph, 0.1)
    lo, hi = 0.0, 1000.0
    for _ in range(80):  # the re-converge time at which h15 alone breaks even at q 0.2, L = the cap of the same run
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ev_A(mid, mid * IT_CAP / (nit or 3), G15, 0.0, p15, 0.0, 0.2) > 0 else (lo, mid)
    print("\nWorst case over the grid (t-based P15, q up to 0.2, L up to the cap): h15 alone, h17 steps %+.1f h; with the patch's h17 chance %+.1f h." % (worst_h15, worst_ea))
    print("Worst case, both hats (t-based P15, q up to 0.2, L up to the cap, kappa and G17 over the grid): %+.1f h." % worst_eb)
    print("Central case (P15 %.3f, q 0.1, L = cap, kappa 0.3, G17 x 1): h15 alone %+.1f h (h17 steps: %+.1f h), h15 + h17 %+.1f h." % (
        p15, cen_a, ev_A(R, Lcap, G15, 0.0, p15, 0.0, 0.1), cen_b))
    print("h15 alone (h17 steps) stays above zero at q 0.2, L = cap, P15 %.3f up to a re-converge of %.1f h (measured %.1f h)." % (p15, lo, R))
    if scen:
        print("\n5. After the rehearsal's step 5 (post-hoc readings of one point; see the module docstring)")
        print("   measured pending dDelta at outer 0 %.4e = %.3f B; G15 (D 50000) %.4e, |c| sqrt(n) %.4e, e %.4e -> model G |c| e = %.4e, rho = %.2f" % (
            dd, carry5, g50, c50, e50, model, rho))
        print("| reading | h15 step threshold (eps) | P15 (3 held-out) | h15 alone: central | h15 alone: worst | both hats: central (kappa 0.3) | both hats: worst |")
        print("|---|---|---|---|---|---|---|")
        for nm, thr, pp15, car, gf0 in scen:
            pk = {"3 held-out": pp15, "4 incl. retro": p_below(list(ratios.values()), thr)}
            ph, pp, _ = p17(0.3, d17, eps17, gf0, carry=car)
            cen_h15 = ev_A(R, Lcap, G15, 0.0, pk["3 held-out"], 0.0, 0.1)
            cen_both = ev_B(R, Lcap, G15, G17h, pk["3 held-out"], ph, 0.1)
            w15 = min(ev_A(R, L, G15, 0.0, v, 0.0, q) for v in pk.values() for L in (R, Lcap) for q in (0.0, 0.1, 0.2))
            wb = min(ev_B(R, L, G15, G17h, v, p17(kap, d17, eps17, gf0 * g, carry=car)[0], q)
                     for v in pk.values() for L in (R, Lcap) for q in (0.0, 0.1, 0.2) for kap in (1.0, 0.3, 0.1) for g in (0.5, 1.0, 2.0))
            print("| %s | %.2f | %.3f | %+.1f | %+.1f | %+.1f | %+.1f |" % (nm, thr, pp15, cen_h15, w15, cen_both, wb))
        print("   central: q 0.1, L = cap; worst: q up to 0.2, L up to the cap, both P15 estimates (and kappa 1, 0.3, 0.1 and G17 x 0.5, 1, 2 of the reading's own G17 for both hats).")
        print("   h17's pending carry under A and B is the measured 0.25 B at D 50000; at D 100000 it is not measured.")
    else:
        print("\n5. The rehearsal's step 5 has not ended (no stage15/release_ls.jsonl with done, or no score_release.log): no post-hoc scenarios.")
    print("Model: errors log-normal in units of eps (k 15, %d points) and 2-D Gaussian (k 17); both are assumptions, not measurements. kappa, q and the" % len(ratios))
    print("G17 factor are scenarios. 'Expected' is under those assumptions, not a probability measured at D 100000.")
    sys.exit(0)


if __name__ == "__main__":
    main()
