"""Summary of m7_zero_mp.py run records: the zero, its last full Newton step and max|g|, |F_nu / F_{nu-2}|, shifts.

    python3 summary.py control control/zero.json          the control: PASS iff the zero is within 1e-12 of the
                                                          certified M = 5 zero in A and w/w_inf; --mutate
                                                          moves the certified A by 2e-12: must FAIL
    python3 summary.py zero REC [REC_LOWER_M ...]         the zero of REC, its harmonic ratios, and its shift from
                                                          each other record's zero or from a literal "A,wf"
    python3 summary.py at REC IT                          the point an iteration was evaluated at (p_in), its
                                                          harmonic ratios, and max|g| there (outer and inner)
"""
import json
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60
CERT5 = {"A": ("2.71857918921174", "2.71857918921175"), "wf": ("0.999228403206567", "0.999228403206568")}
TOL = Decimal("1e-12")


def load(path):
    with open(path) as fh:
        return json.load(fh)


def ratios(z, M):
    mags = {1: z[0]}
    for k, nu in enumerate(range(3, M + 1, 2)):
        b, c = z[2 + 2 * k], z[3 + 2 * k]
        mags[nu] = (b * b + c * c).sqrt()
        print(f"   B{nu} = {b:.15e}, C{nu} = {c:.15e}, |F{nu}| = sqrt(B^2 + C^2) = {mags[nu]:.6e}")
    for nu in range(3, M + 1, 2):
        print(f"   |F{nu}/F{nu - 2}| = {mags[nu] / mags[nu - 2]:.6f}")


def at(path, it):
    d = load(path)
    r = d["history"][int(it)]
    z = [Decimal(x) for x in r["p_in"]]
    print(f"{path}: M = {d['M']}, iteration {r['it']} ({r['mode']}): evaluated at A = {z[0]:.20f}, w/w_inf = "
          f"{z[1]:.20f}")
    print(f"   max|g| {r['g_max']:.3e} (outer {r['g_max_outer']:.3e}, inner {r['g_max_inner']:.3e}); H step "
          f"{r['H_step']:.2e}; full step outer {r['full_step_outer']:.2e}, inner {r['full_step_inner']:.2e}")
    ratios(z, d["M"])
    return 0


def describe(path):
    d = load(path)
    z = [Decimal(x) for x in d["zero"]]
    M = d["M"]
    last = d["history"][-1]
    print(f"{path}: M = {M}, path {d['path']}, {len(d['history'])} iterations, stopped: {d['stopped']}")
    print(f"   zero (it {d['zero_it']}): A = {z[0]:.20f}, w/w_inf = {z[1]:.20f}")
    print(f"   at the zero: max|g| {d['zero_g_max']:.3e}; full Newton step outer {d['zero_full_step_outer']:.2e}, "
          f"inner {d['zero_full_step_inner']:.2e}")
    print(f"   last iteration {last['it']}: max|g| {last['g_max']:.3e}; full step outer {last['full_step_outer']:.2e}, "
          f"inner {last['full_step_inner']:.2e}; sec {sum(r['sec'] for r in d['history']):.0f} in all")
    ratios(z, M)
    return z


def control(path, mutate=False):
    z = describe(path)
    ok = True
    for i, k in enumerate(("A", "wf")):
        lo, hi = (Decimal(x) for x in CERT5[k])
        if mutate and k == "A":
            lo, hi = lo + Decimal("2e-12"), hi + Decimal("2e-12")
            print("   [mutated: certified A + 2e-12]")
        dist = max(lo - z[i], z[i] - hi, Decimal(0))
        ok &= dist <= TOL
        print(f"   {k}: certified [{lo}, {hi}]; distance from it {float(dist):.3e} (bar {float(TOL):g})")
    print(f"CONTROL {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


def zero(path, others):
    z = describe(path)
    for o in others:
        if "," in o and not o.endswith(".json"):
            ref = [Decimal(x) for x in o.split(",")]
            name = o
        else:
            ref = [Decimal(x) for x in load(o)["zero"][:2]]
            name = o
        dA, dw = z[0] - ref[0], z[1] - ref[1]
        print(f"   shift from {name}: A {dA:+.6e}, w/w_inf {dw:+.6e}, norm {(dA * dA + dw * dw).sqrt():.6e}")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "at":
        sys.exit(at(a[1], a[2]))
    sys.exit(control(a[1], "--mutate" in a) if a[0] == "control" else zero(a[1], a[2:]))
