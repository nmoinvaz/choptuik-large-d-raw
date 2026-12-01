"""#1129: A_0's own loss at the join t_J per D (t5, 2026-12-01). For a reference series REF and P-bit series LO_P of the
same D, a and M, the difference |A_0,P(t_J) - A_0,ref(t_J)|, A_0 = sum over k < N of y_k t^k, relative to
max over theta of |Y_f(t_J)| = |A_0 + W*| of the reference (largest over U, V, Q, X, c, G), as in a1_step.py's join and
carry_join.py; loss(P) = that difference over 2^-P (log10); K2's A_0 part: difference + log10 f_P <= BAR.
    a0_loss.py REF.npz STATE LO_1.npz [LO_2.npz ...] [--bar=-64] [--fP=106:4,213:16,425:128] [--json=OUT]
                                                     [--ctl=plant10]
Planted check, in every run: each LO's A_0(t_J) is moved by eps y_0 (order 0, so the move is exact), with
eps = 10^10 2^-P, and the measured difference must land within 0.5 of log10 of the planted move's own size (the
measure then sees a known error). --ctl=plant10 plants 10 eps while predicting eps, so the check must fail (exit 0 iff it
does). Exit 0 iff every planted check passes; the verdict (the lowest of 213, 425 bits passing the bar) is printed."""
import json
import math
import sys

sys.argv = [x for x in sys.argv]
CTL = [x.split("=", 1)[1] for x in sys.argv if x.startswith("--ctl=")]
sys.argv = [x for x in sys.argv if not x.startswith("--ctl=")]
import numpy as np  # noqa: E402
from flint import arb  # noqa: E402

import a1_step as A  # noqa: E402

BAR = -64.0


def main():
    ctl = CTL[0] if CTL else ""
    assert ctl in ("", "plant10"), ctl
    pos = [x for x in sys.argv[1:] if not x.startswith("--")]
    ref, state, los = pos[0], pos[1], pos[2:]
    bar = float(A.opt("bar", str(BAR)))
    fP = {int(k): float(v) for k, v in (x.split(":") for x in A.opt("fP", "106:4,213:16,425:128").split(","))}
    pr = A.load(ref, state, A.MOBDEF)
    from fractions import Fraction
    from flint import fmpq
    tJ = Fraction(1, 2 + pr.a)
    tq = fmpq(tJ.numerator, tJ.denominator)
    cp = 2 * pr.prec + 256
    A0r = A.a0_at(ref, pr, tq, cp)
    ws = A.wstar_at(pr, tq, cp)
    lY = {f: A.lgmax(A0r[f] + ws[f]) for f in A.OUTF}

    def rel(d):
        return max(A.lgmax(d[f]) - lY[f] for f in A.OUTF)

    out = {"ref": ref, "D": pr.D, "N": pr.N, "a": pr.a, "M": pr.M, "ref_prec": pr.prec, "bar": bar, "ctl": ctl,
           "lY": lY, "W_over_Y": rel(ws), "P": {}}
    print(f"D {pr.D:g}, N {pr.N}, a {pr.a}, M {pr.M}; reference {ref} ({pr.prec} bits); log10 relative to "
          f"max|Y_f(t_J)|; |W*(t_J)| {out['W_over_Y']:.2f}; bar {bar:g}" + (f"; control --ctl={ctl}" if ctl else ""),
          flush=True)
    ok_all = True
    y0 = A.a0_at(ref, pr, fmpq(0), cp)  # y_0, the order-0 term
    for lo in los:
        r = np.load(lo)
        P = int(r["prec"])
        assert float(r["D"]) == pr.D and int(float(r["a"])) == pr.a and r["U"].shape[1] == pr.M, lo
        assert min(int(r["K"]), r["U"].shape[0] - 1) >= pr.N - 1, lo
        A0P = A.a0_at(lo, pr, tq, cp)
        d = {f: A0P[f] - A0r[f] for f in A.OUTF}
        diff = rel(d)
        lp = -P * A.L10_2
        # planted move: eps y_0 (order 0)
        eps = arb(10) ** 10 * arb(2) ** -P
        k = arb(10) if ctl == "plant10" else arb(1)
        dp = {f: d[f] + k * eps * y0[f] for f in A.OUTF}
        pred = rel({f: eps * y0[f] for f in A.OUTF})
        meas = rel(dp)
        resolved = pred >= diff + 4
        okp = resolved and abs(meas - pred) <= 0.5
        ok_all &= okp
        f = fP.get(P)
        row = {"lo": lo, "diff": diff, "two_m_P": lp, "loss": diff - lp, "fP": f,
               "k2a": None if f is None else diff + math.log10(f),
               "pass": None if f is None else diff + math.log10(f) <= bar,
               "plant": {"pred": pred, "meas": meas, "resolved": resolved, "ok": okp}}
        out["P"][P] = row
        print(f"P {P}: A_0's difference {diff:.2f}, 2^-P {lp:.2f}, loss {diff - lp:.2f} decades"
              + ("" if f is None else f"; + log10 f_P {row['k2a']:.2f} ({'pass' if row['pass'] else 'FAIL'} at "
                 f"{bar:g})") + f"; plant: predicted {pred:.2f}, measured {meas:.2f}: "
              + ("OK" if okp else ("UNRESOLVED" if not resolved else "FAIL")), flush=True)
    passing = [P for P in (213, 425) if P in out["P"] and out["P"][P]["pass"]]
    out["needs"] = {213: "qd", 425: "od"}[passing[0]] if passing else "beyond od (or not measured)"
    out["plant_ok"] = ok_all
    print(f"precision needed for A_0 at t_J against {bar:g}: {out['needs']}; planted checks "
          f"{'pass' if ok_all else 'FAIL'}")
    if A.opt("json"):
        json.dump(out, open(A.opt("json"), "w"), indent=1, default=str)
    if ctl == "plant10":
        print(f"control --ctl=plant10: {'fired (planted check FAILED)' if not ok_all else 'DID NOT FIRE'}")
        return 0 if not ok_all else 1
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
