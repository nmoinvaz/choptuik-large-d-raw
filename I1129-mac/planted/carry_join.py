"""#1129: b_0's carry to the join, the verdicts of the raw README's "b_0's carry to the join: which precision"
(written 2026-12-01 08:04 UTC, before any run), from the join values that a1_step.py run --save writes.
    carry_join.py REF_SAVE.npz --lo=106:A.npz,213:B.npz,425:C.npz --cmp=106:a.json,213:b.json,425:c.json
                  [--floor=X] [--m0=X] [--fP=106:4,213:16,425:128] [--json=OUT] [--mutate=dd|plant]
                  [--dec=REF_RUN.json]
REF_SAVE is the reference stepper's save (variants 212, g, p<e>, d<P>); each --lo save is a stepper run on a P-bit
series. --cmp gives eps_b0(P), the largest relative difference at order N (ampl.py cmp --K=N --json). Every value is
log10, relative to max over theta of |Y_f(t_J)| = |A_0 + W*| of the reference, largest over U, V, Q, X, c, G.
    m_0^step = |g(t_J)|; floor = |W_212 - W*| of the reference run (or --floor)
    carry(P) = m_0^step + log10(f_P eps_b0(P) + 10^(floor - m_0^step))        K1: carry(P) <= -64
    J(P) = |A_0,P + W_P - A_0 - W*| at t_J                                    K2: J(P) + log10 f_P <= -64
    J_dec(P) = |A_0,P - A_0 + d_P|                                            rule: |J_dec - J| <= 0.5, or both <= -70
    C1: each plant's move |p_e - W_212| within 0.5 of m_0^step - e where that is >= floor + 4; K1 on a plant
        (move <= -64) fails where m_0^step - e >= -61 and passes where <= -67
    C2: the 106-bit series fails K1
--dec takes J_dec(P) from the reference run's JSON (carry.join.d) for each P without a --lo save, and K2 is then judged on
J_dec: use it only where the D 1e3 pilot showed the decomposition rule holds (README, written before the runs).
The stated precision is the lower of 213 (qd) and 425 (od) that passes K1 and K2. Exit 0 iff C1 and C2 pass (the measure
is valid), whatever the verdict.
Controls: --mutate=dd puts the 106-bit save and cmp in every P's place, so K1 and K2 must fail at every P and the verdict
must be BAD (exit 0 iff so). --mutate=plant reads each plant against e + 3, so C1 must fail (exit 0 iff it does)."""
import json
import math
import sys

import numpy as np
import mpmath as mp

OUTF = ("U", "V", "Q", "X", "c", "G")
BAR = -64.0


def opt(name, default=None):
    v = [x.split("=", 1)[1] for x in sys.argv if x.startswith("--" + name + "=")]
    return v[0] if v else default


def pairs(s):
    return {int(k): v for k, v in (x.split(":", 1) for x in s.split(",") if x)}


def vec(z, key):
    return [mp.mpf(str(s)) for s in z[key]]


def lgmax(v):
    m = max(abs(x) for x in v)
    return float(mp.log10(m)) if m else -math.inf


class Save:
    def __init__(self, path):
        z = np.load(path)
        self.path, self.var = path, [str(v) for v in z["variants"]]
        self.D, self.N, self.a, self.prec = float(z["D"]), int(z["N"]), int(z["a"]), int(z["prec"])
        self.A0 = {f: vec(z, f"A0_{f}") for f in OUTF}
        self.Ws = {f: vec(z, f"Ws_{f}") for f in OUTF}
        self.v = {k: {f: vec(z, f"{k}_{f}") for f in OUTF} for k in self.var}


def main():
    mp.mp.dps = 140
    mut = opt("mutate", "")
    ref = Save(sys.argv[1])
    lo_p, cmp_p = pairs(opt("lo", "")), pairs(opt("cmp", ""))
    fP = {int(k): float(v) for k, v in pairs(opt("fP", "106:4,213:16,425:128")).items()}
    if mut == "dd":
        lo_p = {P: lo_p[106] for P in lo_p}
        cmp_p = {P: cmp_p[106] for P in cmp_p}
    lY = {f: lgmax([x + y for x, y in zip(ref.A0[f], ref.Ws[f])]) for f in OUTF}

    def rel(d):
        return max(lgmax(d[f]) - lY[f] for f in OUTF)

    def sub(x, y):
        return {f: [p - q for p, q in zip(x[f], y[f])] for f in OUTF}

    def add(x, y):
        return {f: [p + q for p, q in zip(x[f], y[f])] for f in OUTF}

    out = {"ref": ref.path, "D": ref.D, "N": ref.N, "a": ref.a, "mutate": mut, "lY": lY}
    floor = float(opt("floor")) if opt("floor") else rel(sub(ref.v["212"], ref.Ws))
    m0s = rel(ref.v["g"])
    out.update({"floor": floor, "m0_step": m0s})
    print(f"{ref.path}: D {ref.D:g}, N {ref.N}, a {ref.a}, {ref.prec} bits; log10 relative to max|Y_f(t_J)|; "
          f"floor {floor:.2f}, m_0^step {m0s:.2f}" + (f"; control --mutate={mut}" if mut else ""), flush=True)
    k3 = None
    if opt("m0"):
        k3 = abs(m0s - float(opt("m0"))) <= 0.5
        print(f"K3: m_0^step {m0s:.2f} against the series' {float(opt('m0')):.2f}: {'PASS' if k3 else 'FAIL'}")
    # C1, recomputed from the saved plant values
    c1, pl = True, {}
    for k in ref.var:
        if not k.startswith("p"):
            continue
        e = int(k[1:]) + (3 if mut == "plant" else 0)
        mv = rel(sub(ref.v[k], ref.v["212"]))
        pred = m0s - e
        resolved = pred >= floor + 4
        near = abs(mv - pred) <= 0.5 if resolved else None
        fires = mv > BAR
        need = True if pred >= -61 else (False if pred <= -67 else None)
        ok = near is not False and (need is None or fires == need)
        c1 &= ok
        pl[k] = {"e": e, "move": mv, "pred": pred, "near": near, "fires": fires, "must_fire": need, "ok": ok}
        print(f"C1 {k} (eps 1e-{e}): move {mv:.2f}, predicted {pred:.2f}"
              + (f" (within 0.5: {'yes' if near else 'NO'})" if resolved else " (unresolved)")
              + f"; fires {'yes' if fires else 'no'}, required "
              + {True: "yes", False: "no", None: "either"}[need] + f": {'OK' if ok else 'FAIL'}")
    c1 = c1 and bool(pl)
    out["C1"] = {"pass": c1, "plants": pl}
    print(f"C1: {'PASS' if c1 else 'FAIL'}")
    # per P: carry, J, J_dec
    rows = {}
    for P in sorted(set(lo_p) | set(cmp_p)):
        r = {"fP": fP[P]}
        if P in cmp_p:
            cj = json.load(open(cmp_p[P]))
            assert int(cj["K"]) == ref.N, (cmp_p[P], cj["K"], ref.N)
            eps = max(cj["rel"][f][ref.N] for f in cj["rel"])
            r["eps_b0"] = eps
            r["carry"] = m0s + math.log10(fP[P] * eps + 10 ** (floor - m0s))
            r["K1"] = r["carry"] <= BAR
        if P in lo_p:
            lo = Save(lo_p[P])
            assert (lo.D, lo.N, lo.a) == (ref.D, ref.N, ref.a), lo.path
            dA = sub(lo.A0, ref.A0)
            r["J"] = rel(sub(add(lo.A0, lo.v["212"]), add(ref.A0, ref.Ws)))
            r["J_A0"], r["J_W"] = rel(dA), rel(sub(lo.v["212"], ref.Ws))
            r["K2"] = r["J"] + math.log10(fP[P]) <= BAR
            dk = f"d{lo.prec}"
            if dk in ref.v:
                r["J_dec"] = rel(add(dA, ref.v[dk]))
                r["dec_ok"] = abs(r["J_dec"] - r["J"]) <= 0.5 or (r["J_dec"] <= -70 and r["J"] <= -70)
        rows[P] = r
        print(f"P {P}: f_P {fP[P]:g}"
              + (f", eps_b0 {r['eps_b0']:.3e}, carry {r['carry']:.2f} (K1 {'pass' if r['K1'] else 'FAIL'})"
                 if "carry" in r else "")
              + (f"; J {r['J']:.2f} (A_0 {r['J_A0']:.2f}, W {r['J_W']:.2f}), J + log10 f_P "
                 f"{r['J'] + math.log10(fP[P]):.2f} (K2 {'pass' if r['K2'] else 'FAIL'})" if "J" in r else "")
              + (f"; J_dec {r['J_dec']:.2f} (decomposition {'holds' if r['dec_ok'] else 'FAILS'})"
                 if "J_dec" in r else ""))
        if "J" not in r and opt("dec"):
            dj = json.load(open(opt("dec")))["carry"]["join"]["d"].get(f"d{P}")
            if dj is not None:
                r["J_dec"], r["J_by"] = dj["J_dec"], "J_dec"
                r["K2"] = r["J_dec"] + math.log10(fP[P]) <= BAR
                print(f"P {P}: J_dec {r['J_dec']:.2f} (A_0 {dj['A0']:.2f}, W {dj['W']:.2f}) from {opt('dec')}, "
                      f"J_dec + log10 f_P {r['J_dec'] + math.log10(fP[P]):.2f} (K2 by J_dec "
                      f"{'pass' if r['K2'] else 'FAIL'})")
    out["P"] = rows
    c2 = 106 in rows and rows[106].get("K1") is False
    out["C2"] = c2
    print(f"C2 (the 106-bit series fails K1): {'PASS' if c2 else 'FAIL'}")
    ok = [P for P in (213, 425) if P in rows and rows[P].get("K1") and rows[P].get("K2")]
    verdict = {213: "qd", 425: "od"}[ok[0]] if ok else "BAD"
    if any("K2" not in rows.get(P, {}) for P in (213, 425)):
        verdict = verdict + " (K1 only; J missing for " + ", ".join(str(P) for P in (213, 425)
                                                                    if "K2" not in rows.get(P, {})) + ")"
    out["verdict"] = verdict
    dec = [rows[P]["dec_ok"] for P in rows if "dec_ok" in rows[P]]
    out["decomposition_holds"] = all(dec) if dec else None
    print(f"verdict: {verdict}; decomposition rule " + ("not tested" if not dec else
                                                          ("holds at every P" if all(dec) else "FAILS")))
    valid = c1 and c2 and k3 is not False
    out.update({"K3": k3, "valid": valid})
    if opt("json"):
        json.dump(out, open(opt("json"), "w"), indent=1, default=str)
    if mut == "dd":
        fired = verdict.startswith("BAD") and all(not rows[P].get("K1", True) and not rows[P].get("K2", True)
                                                 for P in rows)
        print(f"control --mutate=dd: {'fired (every P fails K1 and K2, verdict BAD)' if fired else 'DID NOT FIRE'}")
        return 0 if fired else 1
    if mut == "plant":
        print(f"control --mutate=plant: {'fired (C1 FAILED)' if not c1 else 'DID NOT FIRE'}")
        return 0 if not c1 else 1
    print(f"measure {'valid' if valid else 'VOID'}: C1 {'pass' if c1 else 'FAIL'}, C2 {'pass' if c2 else 'FAIL'}"
          + ("" if k3 is None else f", K3 {'pass' if k3 else 'FAIL'}"))
    return 0 if valid else 1


if __name__ == "__main__":
    sys.exit(main())
