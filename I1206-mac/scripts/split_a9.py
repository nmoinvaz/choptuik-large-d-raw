#!/usr/bin/env python3
"""#1206 Amendment 9 (a9/criteria_a9.md): the cut formula as a bottom piece B (rows with D <= 12) and a top piece T (rows with
D >= 6), each a Chebyshev series in 2 zeta - 1 with its own K, joined by w = t^2 (3 - 2t), t = (D - 6)/6, over D 6 to 12.

Rows as A8 (every row in, tables at 36a689988, tilted_points_a7.csv), fits by hp/formula_cut_refit.py's System at 256 bits. Each piece
selects its K by the registered rule (held-out max |z| <= 3.5, final max |r|/sigma <= 3.5, and for T |Delta_inf - ref| <= E on the
held-out fit); v of z is formed at 1024 bits (scan_lib.pred_var's convention), since N^-1 at 256 bits is not certified for T.
A K whose ball solve fails formula_cut_refit's radius guard is a failed K.
    HP_DIR=<main>/hp python3 split_a9.py --plants          the planted check (seeds 1-3), then the controls kb4 and seam on seed 1
    HP_DIR=<main>/hp python3 split_a9.py --real [--d3024 VALUE] [--out DIR]   the selection and the scores S1, S2, S3, S5
    --mutate=seam (T's c_0 + 1e-12), kb4 (K_b forced to 4), shift100 (D 100's value + 1e-15 before its leave-one-out)
"""
import json
import os
import sys
import time

import numpy as np
from flint import arb, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # -I drops the script's directory
import scan_lib as S  # noqa: E402
import scan_real as SR  # noqa: E402

R = S.R
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
HERE = os.path.dirname(os.path.abspath(__file__))
TILTED = os.path.join(HERE, "..", "step1", "tilted_points_a7.csv")
COMMIT, NS, BITS, VBITS = "36a689988", -18.2, 256, 1024
KB, KT = [8, 12, 16, 20, 24, 28, 32], [32, 40, 48, 56, 64]
LO, HI, ZBAR = 6.0, 12.0, 3.5
DI, E = R.ladder()
MUT = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--mutate=")), None)
assert MUT in (None, "seam", "kb4", "shift100"), MUT

LOW = {"3.028": "2.2929411656406281688460111141285826348546830529869",     # raw I1153-dh610/march ff85db2da, mq_done_D3.028.txt
       "3.026": "2.2718554641530189243506213171582748181044482198336"}     # mq_done_D3.026.txt
D125 = "1.725192875903834132783473442032952030701"                         # win2's full solve, in no fit
S2BAR = {"100": 3.681e-17, "150": 3.029e-19, "125": 6.755e-19}             # A8 K 48's misses (leave-one-out at 100 and 150)


def sigma_low(Ds):
    """the registered single-M sigma model, 3 exp(a + b D), through its values at D 3.031 and 3.0325 (predict_new.py)"""
    s1, s2 = 4.811859e-09, 3.420250e-09
    b = (np.log(s2) - np.log(s1)) / (3.0325 - 3.031)
    return s1 * np.exp(b * (float(Ds) - 3.031))


def at(c, Ds):
    """the series c at the decimal D string Ds, at BITS"""
    T = R.basis([R.Row(float(Ds), Ds, arb(0), 1.0, "eval")], NS, len(c) - 1, BITS)[0]
    ctx.prec = BITS
    return sum((ck * t for ck, t in zip(c, T)), arb(0))


def joined(cb, ct, Ds):
    D = float(Ds)
    if D <= LO:
        return at(cb, Ds)
    if D >= HI:
        return at(ct, Ds)
    t = (D - LO) / (HI - LO)
    w = arb(t * t * (3 - 2 * t))
    return (1 - w) * at(cb, Ds) + w * at(ct, Ds)


class Piece:
    def __init__(self, name, rows, idx, held, Ks, TB, TV):
        self.name, self.rows, self.idx, self.held, self.Ks = name, rows, idx, held, Ks
        self.fin, self.ho, self.v, self.err = {}, {}, {}, {}
        use_h = [i for i in idx if i not in held]
        for K in Ks:
            t0 = time.time()
            self.ho[K] = R.System(rows, TB, use_h, K, BITS)
            self.fin[K] = R.System(rows, TB, idx, K, BITS)
            self.v[K] = S.pred_var(R.System(rows, TV, use_h, K, VBITS), held)
            print(f"  {name} K {K}: systems in {time.time() - t0:.1f} s", flush=True)

    def scan(self, y, dref, force=None):
        """per K: (max |z| held-out, max |r|/sigma final, Delta_inf(held-out) - dref, final coefficients) or the guard's message"""
        out = {}
        for K in ([force] if force else self.Ks):
            try:
                ch, cf = self.ho[K].solve(y), self.fin[K].solve(y)
            except ValueError as e:
                out[K] = {"guard": str(e)}
                continue
            z = self.ho[K].resid(ch, self.held, y) / np.sqrt(1 + self.v[K])
            rs = self.fin[K].resid(cf, self.idx, y)
            out[K] = {"z": float(np.max(np.abs(z))), "rs": float(np.max(np.abs(rs))), "dinf": float(self.ho[K].delta_inf(ch) - dref),
                      "dinf_final": float(self.fin[K].delta_inf(cf) - dref), "c": cf}
        return out

    def select(self, res, top):
        for K, m in res.items():
            if "guard" in m:
                continue
            if m["z"] <= ZBAR and m["rs"] <= ZBAR and (not top or abs(m["dinf"]) <= E):
                return K
        return None


def table(name, res):
    print(f"\n{name}: K, held-out max |z|, final max |r|/sigma, Delta_inf - ref (held-out, final)")
    for K, m in res.items():
        if "guard" in m:
            print(f"  K {K:3d}  guard: {m['guard']}")
        else:
            print(f"  K {K:3d}  {m['z']:9.3g}  {m['rs']:9.3g}  {m['dinf']:11.3e}  {m['dinf_final']:11.3e}")


def seam(cb, ct, rows, idx_ov):
    grid = [f"{LO + j / 10:.1f}" for j in range(61)]
    d = max(abs(float(at(cb, g) - at(ct, g))) for g in grid)
    bar = 3 * max(rows[i].sigma for i in idx_ov)
    return d, bar


def setup():
    rows = SR.load(1e-25, 1.0, True, TILTED, commit=COMMIT)
    assert len(rows) == 1292, len(rows)
    Kmax = max(KT) + 8
    t0 = time.time()
    TB, TV = R.basis(rows, NS, Kmax, BITS), R.basis(rows, NS, Kmax, VBITS)
    print(f"{len(rows)} rows; bases to K {Kmax} at {BITS} and {VBITS} bits in {time.time() - t0:.1f} s", flush=True)
    allr = range(len(rows))
    ib = [i for i in allr if rows[i].D <= HI]
    it = [i for i in allr if rows[i].D >= LO]
    iov = [i for i in ib if rows[i].D >= LO]
    ht = [i for i in ib if rows[i].role == "Ht"]
    hd = [i for i in it if rows[i].role == "Hd"]
    print(f"B {len(ib)} rows (H_t {[rows[i].D for i in ht]}), T {len(it)} rows (H_d {[rows[i].D for i in hd]}), overlap {len(iov)}")
    B = Piece("B", rows, ib, ht, KB, TB, TV)
    T = Piece("T", rows, it, hd, KT, TB, TV)
    return rows, TB, TV, B, T, iov


def plants(rows, B, T, iov):
    j = json.load(open(os.path.join(os.path.dirname(R.__file__), "data", "formula_cut_refit_ns-18.2_K56_allrows.json")))
    ctx.prec = BITS
    c56 = [arb(s) for s in j["c"]]
    truth = [at(c56, r.Ds) for r in rows]
    tinf = sum((ck * (1 if k % 2 == 0 else -1) for k, ck in enumerate(c56)), arb(0))
    pts = {Ds: at(c56, Ds) for Ds in ("3.028", "3.026", "100", "125", "150")}
    bars = {"3.028": sigma_low("3.028"), "3.026": sigma_low("3.026"), "100": S2BAR["100"], "125": S2BAR["125"], "150": S2BAR["150"]}
    ok_all = True
    for seed in (1, 2, 3):
        g = np.random.default_rng(seed)
        y = [truth[i] + arb(float(rows[i].sigma * g.standard_normal())) for i in range(len(rows))]
        force_b = 4 if MUT == "kb4" else None
        if force_b:
            B.fin[4] = R.System(rows, B.fin[8].T, B.idx, 4, BITS)
            B.ho[4] = R.System(rows, B.fin[8].T, [i for i in B.idx if i not in B.held], 4, BITS)
            B.v[4] = np.zeros(len(B.held))
        rb, rt = B.scan(y, tinf, force_b), T.scan(y, tinf)
        table(f"plant seed {seed}, B", rb)
        table(f"plant seed {seed}, T", rt)
        kb = force_b or B.select(rb, False)
        kt = T.select(rt, True)
        print(f"plant seed {seed}: selected K_b {kb}, K_t {kt}")
        if kb is None or kt is None:
            ok_all = False
            continue
        cb, ct = rb[kb]["c"], list(rt[kt]["c"])
        if MUT == "seam":
            ct[0] = ct[0] + arb("1e-12")
        good = True
        for Ds, tv in pts.items():
            err = float(joined(cb, ct, Ds) - tv)
            p = abs(err) <= bars[Ds]
            good &= p
            print(f"  D {Ds:6s}: joined - truth {err:11.3e}  bar {bars[Ds]:.3e}  {'PASS' if p else 'FAIL'}")
        d, bar = seam(cb, ct, rows, iov)
        p = d <= bar
        good &= p
        print(f"  seam: max |B - T| on [6, 12] {d:.3e}, bar {bar:.3e}  {'PASS' if p else 'FAIL'}")
        print(f"plant seed {seed}: {'PASS' if good else 'FAIL'}", flush=True)
        ok_all &= good
    print(f"\nplanted check: {'PASS' if ok_all else 'FAIL'} (mutation {MUT})")
    return ok_all


def real(rows, TB, B, T, iov):
    y = [r.y for r in rows]
    ctx.prec = BITS
    dref = arb(DI)                                  # the ladder's Delta_inf is a decimal string
    rb, rt = B.scan(y, dref), T.scan(y, dref)
    table("real B", rb)
    table("real T", rt)
    kb, kt = B.select(rb, False), T.select(rt, True)
    print(f"\nselected K_b {kb}, K_t {kt}")
    if kb is None or kt is None:
        print("no selected K: A9 has no verdict")
        return False
    if MUT == "kb4":
        kb = 4
        rb[4] = {"c": R.System(rows, TB, B.idx, 4, BITS).solve(y)}
    cb, ct = rb[kb]["c"], list(rt[kt]["c"])
    if MUT == "seam":
        ct[0] = ct[0] + arb("1e-12")
    verdict = {}
    low = dict(LOW)
    if arg("--d3024", None):
        low["3.024"] = arg("--d3024", None)
    print("\nS1 (the bottom; joined formula - solve, sigma model3x)")
    s1 = True
    for Ds, v in low.items():
        r = float(joined(cb, ct, Ds) - arb(v))
        s = sigma_low(Ds)
        s1 &= abs(r) <= s
        print(f"  D {Ds}: {r:11.3e}  = {r / s:7.3f} sigma (sigma {s:.3e})")
    verdict["S1"] = s1
    print("\nS2 (the gap; T at K_t)")
    s2 = True
    for Ds in ("100", "150"):
        i = next(j for j in T.idx if rows[j].Ds in (Ds, Ds + ".0") or rows[j].D == float(Ds))
        yy = list(y)
        if MUT == "shift100" and Ds == "100":
            yy[i] = yy[i] + arb("1e-15")
        sy = R.System(rows, TB, [j for j in T.idx if j != i], kt, BITS)
        c = sy.solve(yy)
        r = float(sy.value(c, i) - yy[i])
        s2 &= abs(r) <= S2BAR[Ds]
        print(f"  D {Ds} left out: miss {r:11.3e}  bar {S2BAR[Ds]:.3e}  {'PASS' if abs(r) <= S2BAR[Ds] else 'FAIL'}  (sigma {rows[i].sigma:.2e})")
    r = float(at(ct, "125") - arb(D125))
    s2 &= abs(r) <= S2BAR["125"]
    print(f"  D 125 (in no fit): miss {r:11.3e}  bar {S2BAR['125']:.3e}  {'PASS' if abs(r) <= S2BAR['125'] else 'FAIL'}")
    verdict["S2"] = s2
    d, bar = seam(cb, ct, rows, iov)
    verdict["S3"] = d <= bar
    print(f"\nS3 seam: max |B - T| on [6, 12] {d:.3e}, bar {bar:.3e}  {'PASS' if d <= bar else 'FAIL'}")
    dinf = float(T.fin[kt].delta_inf(ct) - dref)
    verdict["S5"] = abs(dinf) <= E
    print(f"S5: Delta_inf(T) - ladder {dinf:.3e}, E {E:.3e}  {'PASS' if abs(dinf) <= E else 'FAIL'}")
    print("\nspreads over fit choices (not bounds): piece at K + 8 minus K")
    for name, P, K, c in (("B", B, kb, cb), ("T", T, kt, ct)):
        try:
            c8 = R.System(rows, TB, P.idx, K + 8, BITS).solve(y)
        except ValueError as e:
            print(f"  {name} K {K + 8}: guard: {e}")
            continue
        pts = list(low) if name == "B" else ["100", "125", "150", "1000", "10000"]
        print(f"  {name} K {K + 8} - K {K}: " + ", ".join(f"D {p} {float(at(c8, p) - at(c, p)):.2e}" for p in pts))
    print(f"\nverdict {verdict}: {'A9 PASSES' if all(verdict.values()) else 'A9 FAILS'} (mutation {MUT})")
    out = arg("--out", None)
    if out and MUT is None:
        os.makedirs(out, exist_ok=True)
        for name, K, c in (("B", kb, cb), ("T", kt, ct)):
            json.dump({"piece": name, "K": K, "n_s": NS, "rows": "D <= 12" if name == "B" else "D >= 6", "join": "w = t^2 (3 - 2t), t = (D - 6)/6",
                       "c": [c_.mid().str(50, radius=False) for c_ in c], "verdict": verdict},
                      open(os.path.join(out, f"a9_{name}_K{K}.json"), "w"), indent=1)
    return all(verdict.values())


def main():
    rows, TB, TV, B, T, iov = setup()
    ok = True
    if "--plants" in sys.argv:
        ok &= plants(rows, B, T, iov)
    if "--real" in sys.argv:
        ok &= real(rows, TB, B, T, iov)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
