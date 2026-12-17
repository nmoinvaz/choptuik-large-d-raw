#!/usr/bin/env python3
"""m470 reading code for the step map (rules: README.md, registered before the first evaluation).
usage: stepmap.py report                 reads the vectors (m470_vectors, m462 k0, m460 mut), applies the rules, exit code as the README
       stepmap.py selftest [--mutate=noscale|nopresent|flatband|noctl2|noul]   planted A(s) through the same reading code (no vectors)
exit: 0 a reading is printed; 3 pipeline control (s40_1 != m460 mut); 4 smooth-block control; 5 selftest failed; 6 missing or non-finite vector; 7 cross-check of the prior numbers"""
import sys, os, json, math, argparse
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "m462_linescan"))
import lscan
import prior as PR

H = os.path.expanduser("~/Source/i1274-scratch")
VEC = H + "/m470_vectors"
SS = (24, 28, 32, 36, 40)
ROUGH, SMOOTHB = ["n6.a", "n7.p", "n6.c", "n7.m"], ["n7.c", "n8.p", "n8.c", "n5.a"]
# registered numbers (README table): A20, c_B, Sigma_B
REG = {"n6.a": (1.148e-4, 1.241e8, 7.84e-5), "n7.p": (4.370e-5, 4.719e7, 3.18e-8), "n6.c": (9.101e-6, 9.996e6, 4.65e-9), "n7.m": (8.293e-9, 9.045e3, 7.36e-14),
       "n7.c": (5.693e-8, 6.256e4, None), "n8.p": (3.110e-7, 3.418e5, None), "n8.c": (1.183e-8, 1.300e4, None), "n5.a": (3.286e-9, 3.614e3, None)}
MUT = ""
L16 = math.log(16.0)


def expo(A, s):
    """e with A(s)/A(s+4) = 16^e, h(s) = 2^-s"""
    a, b = max(A[s], 1e-300), max(A[s + 4], 1e-300)
    return math.log(a / b) / (math.log(2.0) if MUT == "noscale" else L16)


def classify(A, S):
    """README reading rule on the last two intervals"""
    pres = all(A[s] >= 3 * S[s] for s in (32, 36, 40))
    if A[36] < 3 * S[36] and A[40] < 3 * S[40] and MUT != "nopresent": return "SMOOTH"
    if pres:
        e1, e2 = expo(A, 32), expo(A, 36)
        flat = 1.0 if MUT == "flatband" else 0.3
        if e1 <= flat and e2 <= flat: return "FLOOR"
        if 1.6 <= e1 <= 2.4 and 1.6 <= e2 <= 2.4: return "DIFFERENTIABLE"
        if 0.4 <= e1 <= 1.4 and 0.4 <= e2 <= 1.4: return "HOELDER"
    return "BETWEEN"


def crossover(A, Sigma):
    """s* = the smallest s in the map with A(s) < 0.3 Sigma (period about 2 pi 2^-s*); None if A stays above 0.3 Sigma down to 2^-40"""
    for s in SS:
        if A[s] < 0.3 * Sigma: return s
    return None


def ulp_ok(cls, A, S, T, Su):
    """secondary: T against the class's expectation from A(40); None for BETWEEN"""
    A40 = A[40]
    if cls == "FLOOR": lo, hi = 0.1 * A40, 3 * A40
    elif cls == "DIFFERENTIABLE": lo, hi = A40 / 4096 / 10, A40 / 4096 * 10 + Su
    elif cls == "HOELDER":
        e = 0.5 * (expo(A, 32) + expo(A, 36)); x = A40 * 2.0 ** (-11 * min(e, 1.0)); lo, hi = x / 10, x * 10
    elif cls == "SMOOTH": lo, hi = 0.0, 10 * (Su + 1e-27)
    else: return None
    return bool(lo <= T <= hi) if MUT != "noul" else True


# ---- selftest ---------------------------------------------------------------------------------------------------------------------------

def planted():
    S = {s: 1.241e8 * (2.0 ** -s) ** 2 for s in SS}; Sg = 7.84e-5; Su = 2.5e-20
    h = lambda s: 2.0 ** -s
    cases = {
        "smooth": ({s: 1.2 * S[s] for s in SS}, "SMOOTH"),
        "flat": ({s: 5e-5 for s in SS}, "FLOOR"),
        "hoelder 0.76": ({s: Sg * (h(s) / 1e-6) ** 0.76 for s in SS}, "HOELDER"),
        "differentiable, crossover 28": ({s: min(Sg, 8.7e10 * h(s) ** 2) for s in SS}, "DIFFERENTIABLE"),
        "between (e = 1.5)": ({s: Sg * (h(s) / 1e-6) ** 1.5 for s in SS}, "BETWEEN"),
        "between (flat then falling)": ({24: 5e-5, 28: 5e-5, 32: 5e-5, 36: 5e-5, 40: 5e-5 / 16 ** 2}, "BETWEEN"),
    }
    ok = True
    for name, (A, want) in cases.items():
        got = classify(A, S)
        ok &= got == want
        print(f"  planted {name:30s}: reads {got:15s} (want {want:15s}): {'ok' if got == want else 'FAIL'}")
    # crossover of the planted differentiable case
    Ad = cases["differentiable, crossover 28"][0]
    sc = crossover(Ad, Sg); ok &= sc == 28; print(f"  planted crossover: s* = {sc} (want 28): {'ok' if sc == 28 else 'FAIL'}")
    # ulp expectations
    Af, Ah = cases["flat"][0], cases["hoelder 0.76"][0]
    for nm, cls, A, T, want in (("flat, T = A", "FLOOR", Af, 3e-5, True), ("flat, T = 1e-17", "FLOOR", Af, 1e-17, False),
                                ("differentiable, T = A/4096", "DIFFERENTIABLE", Ad, Ad[40] / 4096, True), ("differentiable, T = A", "DIFFERENTIABLE", Ad, Ad[40], False),
                                ("hoelder, T = A 2^-8.36", "HOELDER", Ah, Ah[40] * 2.0 ** (-11 * 0.76), True), ("hoelder, T = 1e-20", "HOELDER", Ah, 1e-20, False)):
        got = ulp_ok(cls, A, S, T, Su); ok &= got == want
        print(f"  planted ulp {nm:28s}: consistent = {got} (want {want}): {'ok' if got == want else 'FAIL'}")
    # smooth-block control: a smooth block reads in [0.4, 2.5]; a rough one must fail it
    Sk = {s: 6.256e4 * (2.0 ** -s) ** 2 for s in SS}
    good, bad = smooth_ok({s: 1.1 * Sk[s] for s in SS}, Sk), smooth_ok({s: 30 * Sk[s] for s in SS}, Sk)
    ok &= good and not bad
    print(f"  planted smooth-block control: smooth block passes = {good}, a block 30x above S passes = {bad} (want True, False): {'ok' if good and not bad else 'FAIL'}")
    return ok


def smooth_ok(A, S):
    if MUT == "noctl2": return True
    return all((S[s] < 1e-22) or (0.4 <= A[s] / S[s] <= 2.5) for s in SS)


# ---- report -----------------------------------------------------------------------------------------------------------------------------

def ld(d, n):
    z = np.load(f"{d}/{n}.npz"); return lscan.to_int(z["fh"], z["fl"])


def report():
    names = [f"s{s}_{k}" for s in SS for k in (1, 2)] + ["u51"]
    try:
        V = {n: ld(VEC, n) for n in names}
        k0 = ld(H + "/m462_vectors", "k0"); mut = ld(H + "/m460_vectors", "mut")
        for n, v in list(V.items()) + [("k0", k0)]:
            if not np.isfinite(lscan.to_float(v)).all(): print("non-finite vector", n); return 6
    except (FileNotFoundError, FloatingPointError) as e:
        print("missing or non-finite vector:", e); return 6
    print(f"vectors: {len(names)} new + k0: all finite, {lscan.to_float(k0).size} entries each: ok")
    same = bool(np.array_equal(V["s40_1"], mut)) if hasattr(V["s40_1"], "shape") else (V["s40_1"] == mut)
    print(f"control 1 (pipeline): s40_1 equals m460's mut bit for bit: {'yes' if same else 'NO'}")
    if not same: return 3
    Pn = PR.prior()
    for b in ROUGH + SMOOTHB:
        a20, c, sg = REG[b]
        bad = [(nm, got, want) for nm, got, want in (("A20", Pn[b]["A20"], a20), ("c", Pn[b]["c"], c), ("Sigma", Pn[b]["Sigma"], sg)) if want and abs(got / want - 1) > 0.01]
        if bad: print("cross-check of the prior numbers failed:", b, bad); return 7
    print("cross-check of the registered A20, c_B, Sigma_B to 1%: ok")
    A, S, Sg = {}, {}, {}
    for b in ROUGH + SMOOTHB:
        A[b] = {}
        for s in SS:
            d2 = V[f"s{s}_2"] - 2 * V[f"s{s}_1"] + k0
            A[b][s] = float(np.abs(lscan.to_float(d2)[lscan.IDX[b]]).max())
        S[b] = Pn[b]["S"]
    rc = 0
    print("\nA_B(s) = max |d2|, S_B(s) = c_B h^2, ratio, resolvable (Sigma >= 10 S), present (A >= 3 S); e between s and s+4 (A ~ h^e)")
    for b in ROUGH + SMOOTHB:
        print(f"{b}:")
        for s in SS:
            res = (Pn[b]["Sigma"] >= 10 * S[b][s]) if b in ROUGH else None
            pr = A[b][s] >= 3 * S[b][s]
            e = f"{expo(A[b], s):6.2f}" if s < 40 else "      "
            print(f"  s {s}: A {A[b][s]:10.3e}  S {S[b][s]:10.3e}  A/S {A[b][s] / S[b][s]:9.3g}  resolvable {str(res):5s} present {str(pr):5s}  e({s}->{s + 4}) {e}")
    cok = {b: smooth_ok(A[b], S[b]) for b in SMOOTHB}
    print("\ncontrol 2 (smooth blocks read A/S in [0.4, 2.5] where S >= 1e-22):", ", ".join(f"{b} {'ok' if v else 'FAILS'}" for b, v in cok.items()))
    if not all(cok.values()): rc = 4
    # the ulp statistic
    Tn = {}
    for b in ROUGH:
        T = (2048 * V["u51"] - V["s40_1"])
        Tn[b] = float(np.abs(lscan.to_float(T)[lscan.IDX[b]]).max()) / 2048
    print("\nclasses (rule on the last two intervals) and the ulp statistic T = max |F(u51) - 2^-11 F(s40_1)|:")
    cls = {}
    for b in ROUGH:
        cls[b] = classify(A[b], S[b]); sc = crossover(A[b], Pn[b]["Sigma"]); uo = ulp_ok(cls[b], A[b], S[b], Tn[b], Pn[b]["Su"])
        per = f", period about 2 pi 2^-{sc} = {2 * math.pi * 2.0 ** -sc:.2e}" if sc and cls[b] == "DIFFERENTIABLE" else ""
        e1, e2 = expo(A[b], 32), expo(A[b], 36)
        print(f"  {b}: {cls[b]:14s} e(32->36) {e1:5.2f} e(36->40) {e2:5.2f}; s* = {sc}{per}; T {Tn[b]:.3e} (smooth Su {Pn[b]['Su']:.2e}, A(40) {A[b][40]:.3e}); ulp consistent with the class: {uo}")
    ra = cls["n6.a"] if cls["n6.a"] == cls["n7.p"] else f"blocks disagree (n6.a {cls['n6.a']}, n7.p {cls['n7.p']})"
    print(f"\nREADING: {ra}" + ("   [control 2 failed: not used]" if rc == 4 else ""))
    json.dump(dict(A=A, S={b: {str(k): v for k, v in S[b].items()} for b in S}, classes=cls, T=Tn, reading=ra, controls=dict(smooth_blocks=cok), exit=rc),
              open(os.path.join(HERE, "stepmap_results.json"), "w"), indent=1, default=str)
    return rc


def main():
    global MUT
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["report", "selftest"]); ap.add_argument("--mutate", default="")
    a = ap.parse_args(); MUT = a.mutate
    if a.cmd == "selftest":
        ok = planted(); print("selftest:", "ok" if ok else "FAILED"); sys.exit(0 if ok else 5)
    print("selftest first:"); ok = planted()
    if not ok: print("selftest FAILED: no reading"); sys.exit(5)
    sys.exit(report())


if __name__ == "__main__":
    main()
