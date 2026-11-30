"""#1129: what the nearest singularities z = 0 (t = 1) and z = infinity (t = -1/a; w = -1) imply for the horizon series at
the join, if they are the nearest (the measured slopes at a = 1, 8, 63 are compared in judge_lever.py).
    join_rate.py [--json=OUT.json]
t = (1 - z)/(1 + a z), w = (1 - z)/z. Per order the terms at the join fall by
    r_t(a, z_J) = max(t_J, a t_J), t_J = (1 - z_J)/(1 + a z_J);   r_w(z_J) = (1 - z_J)/z_J  (the limit a -> infinity).
k_0(eps) = log10(eps)/log10(r), the order from which the terms are below eps relative to the first. a_max(N): the largest a
with k_0(1e-64) <= N at z_J = 1/2, i.e. a/(2 + a) <= 10^(-64/N)."""
import sys
import json
import math


def r_t(a, zJ):
    tJ = (1 - zJ) / (1 + a * zJ)
    return max(tJ, a * tJ)


def r_w(zJ):
    return (1 - zJ) / zJ


def k0(r, eps=1e-64):
    return math.log10(eps) / math.log10(r) if r < 1 else math.inf


def main():
    out = dict(rows_a=[], rows_zJ=[], a_max=[])
    print("z_J = 1/2: per a, the rate a/(2 + a) and k_0(1e-64)")
    for a in (1, 5.8, 8, 63, 511, math.inf):
        r = 1.0 if math.isinf(a) else r_t(a, 0.5)
        out["rows_a"].append(dict(a=a, r=r, log10_r=math.log10(r), k0=k0(r)))
        print(f"  a {a}: r {r:.5f}, log10 r {math.log10(r):.5f}, k_0 {k0(r):.0f}")
    print("a_max(N): largest a with k_0(1e-64) <= N at z_J = 1/2")
    for N in (499, 999, 4999, 9999):
        q = 10 ** (-64 / N)
        am = 2 * q / (1 - q)
        out["a_max"].append(dict(N=N, a_max=am))
        print(f"  N {N}: a_max {am:.2f}")
    print("per join z_J: the rate at a = 1 (t) and in w, and k_0(1e-64)")
    for zJ in (0.5, 0.6, 2 / 3, 0.75, 0.8, 0.9):
        r1, rw = r_t(1, zJ), r_w(zJ)
        out["rows_zJ"].append(dict(zJ=zJ, r_t1=r1, k0_t1=k0(r1), r_w=rw, k0_w=k0(rw)))
        print(f"  z_J {zJ:.4f}: t (a = 1) r {r1:.4f} k_0 {k0(r1):.0f}; w r {rw:.4f} k_0 {k0(rw):.0f}")
    jo = next((x.split("=", 1)[1] for x in sys.argv if x.startswith("--json=")), None)
    if jo:
        with open(jo, "w") as fh:
            json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
