"""#1129: the lever (a = 63, 511) and the w series (a = inf) at D 1e3, judged by the rule of ../README.md (16:34 and
17:09 UTC, before the runs): dd's forward recurrence meets the D 1e3 bar at that a iff eps_N <= 2.3e-25.
    judge_lever.py A:CMP.json:SERIES.npz [...] [--out=OUT.json]
CMP.json: ampl.py cmp 106 against 326 bits to K = N (--json). SERIES.npz: the 326-bit series (for the decay at the join,
reported, not judged). Per a: eps_N, G, R, W from judge_qd.analyse at u = 2^-106; the decay from wdecay.analyse, as
L(N - 1) (largest over fields of log10 |y_k| x_J^k / max_j |y_j| x_J^j at k = N - 1) and the slope of L over orders
50..200 (above the 641-bit floor at a = 1) against log10(max(1, a)/(2 + a)), the rate set by z = infinity (t = -1/a) for a >= 1 (0 for w); the coefficients' own growth, that slope minus
log10 x_J, against log10 a (z = infinity at t = -1/a gives |y_k| ~ a^k; 0 for w). Exit 0 always: the verdicts are
printed."""
import sys
import json
import math

sys.argv, ARGV = sys.argv[:1], sys.argv
import judge_qd  # noqa: E402
import wdecay  # noqa: E402

BAR = 2.3e-25


def slope(xs, ys):
    xm, ym = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((x - xm) * (y - ym) for x, y in zip(xs, ys)) / sum((x - xm) ** 2 for x in xs)


def main():
    rows = []
    for spec in [x for x in ARGV[1:] if not x.startswith("--")]:
        a, cj, npz = spec.split(":")
        c = json.load(open(cj))
        r = judge_qd.analyse(c)
        N = r["N"]
        d = wdecay.analyse(npz, N)
        ks = list(range(50, 201))
        rate = slope(ks, [d["L"][k] for k in ks])
        af = float(a)
        pred = 0.0 if math.isinf(af) else math.log10(max(1.0, af) / (2 + af))
        grow = rate - math.log10(d["xJ"])
        gpred = 0.0 if math.isinf(af) else math.log10(af)
        ok = r["eps_N"] <= BAR
        row = dict(a=a, N=N, eps_N=r["eps_N"], growth=math.log10(r["eps_N"] / 2.0 ** -r["bits"]), G=r["G"], R=r["R"],
                   W_runs=r["W_runs"], sat=r["sat"], verdict="PASS" if ok else "FAIL", L_Nm1=d["L"][N - 1],
                   rate_50_200=rate, rate_pred=pred, k0=d["k0"], coef_growth=grow, coef_growth_pred=gpred)
        rows.append(row)
        print(f"a {a}: eps_N {r['eps_N']:.3e} (bits {r['bits']}, growth {row['growth']:.2f} decades), G {r['G']:.2f}, "
              f"R {r['R']:.2f}, W {r['W_runs']}{', SATURATED' if r['sat'] else ''}: eps_N <= {BAR:.1e} "
              f"{row['verdict']}; join decay: slope 50..200 {rate:.4f} decades/order (z = inf predicts {pred:.4f}), "
              f"L(N-1) {row['L_Nm1']:.1f}, k_0 {d['k0']}; log10 |y_k| per order {grow:.4f} (log10 a {gpred:.4f})",
              flush=True)
    o = next((x.split("=", 1)[1] for x in ARGV if x.startswith("--out=")), None)
    if o:
        with open(o, "w") as fh:
            json.dump(rows, fh, indent=1)


if __name__ == "__main__":
    main()
