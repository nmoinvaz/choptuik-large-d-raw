"""#1129, option (a) step 2: coefficient products of one residual's series and of the horizon Jacobian columns, today
against option (a), by counting index pairs order by order (no closed forms).
Today: the horizon series to ks (every order a full convolution, k + 1 pairs at order k) and the interior Taylor
steps (kt + 1 orders each), as #1126's cost_s.py (its cost.json gives ks, steps, kt, k_0, K_0).
Option (a): A_0 to k_0 and the centre series F_0 to K_0 in full; the continuation k_0 < k < N by low x late pairs
only (one index <= k_0; late x late is below (A_0's tail)^2); A_1's k_1 orders (A_0 x A_1 pairs in full, and the
forcing E(A_0) at orders N + i, whose pairs need one index <= k_0). Every bilinear term counts once, as in cost_s.py.
Jacobian: the M + 1 horizon columns (m_h, Delta) by forward tangents, each at twice its primal's pairs (d(ab) = a db
+ da b). Exponent range: the late orders at Moebius a span (1 - t_l)^-N between order N and the band's peak.
Precision weight (--w=W --lane=qd|od): a pair in the high lane costs W dd pairs (time_prec.py's ratio). Today's
series runs in one lane, the high one; option (a) forms A_0 and F_0 in the high lane and the late orders and A_1 in
double-double (step 1's rule). The weighted columns count in dd pairs, with A_0's own Jacobian columns (high lane)
included. Writes cost_a.json, or cost_a_<lane>.json with --lane.
Usage: cost_a.py COST.json [--k1=K] [--w=W --lane=qd|od] [--mutate=late|selftest]"""
import sys
import json
import math

MUT = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
W_OD = next((float(a.split("=")[1]) for a in sys.argv if a.startswith("--w=")), None)
LANE = next((a.split("=")[1] for a in sys.argv if a.startswith("--lane=")), None)
K1 = next((int(a.split("=")[1]) for a in sys.argv if a.startswith("--k1=")), None)
args = [a for a in sys.argv[1:] if not a.startswith("--")]


def full(K):
    """pairs of a full convolution through order K"""
    return sum(k + 1 for k in range(K + 1))


def late(k0, N, mut=MUT):
    """pairs at orders k0 < k < N with one index <= k0"""
    if mut == "late":
        return sum(k + 1 for k in range(k0 + 1, N))
    return sum(min(k + 1, 2 * (k0 + 1)) for k in range(k0 + 1, N))


def band1(k0, k1):
    """A_1's orders 0..k1-1: A_0 x A_1 and A_1 x A_0 in full, the forcing's low x late pairs"""
    return sum(2 * (i + 1) for i in range(k1)) + sum(2 * max(0, k0 + 1 - i) for i in range(k1))


def selftest():
    """late()'s per-order count against brute-force enumeration of the pairs (small case); FAILs under --mutate=late"""
    k0, N = 6, 40
    brute = sum(1 for k in range(k0 + 1, N) for i in range(k + 1) if min(i, k - i) <= k0)
    got = late(k0, N)
    ok = brute == got
    print(f"selftest: late pairs k0 {k0}, N {N}: enumerated {brute}, counted {got}: {'PASS' if ok else 'FAIL'}")
    return ok


ok = selftest()
if MUT == "selftest" or not args:
    sys.exit(0 if ok else 1)
rows = json.load(open(args[0]))["rows"]
XL = {1000.0: 0.7, 20000.0: 0.7067531041047617, 100000.0: 0.707036065559101}
print("| D | N | M | k_0 | K_0 | k_1 | ks today | today residual | (a) od part | (a) late part | (a) A_1 part | ratio |"
      " today J cols | (a) J cols late+A_1 | log10 range a=1 |" + (" w today | w (a) | w ratio | w today J | w (a) J |"
      " w J ratio |" if W_OD else ""))
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|" + ("---|" * 6 if W_OD else ""))
out = []
for r in rows:
    D = r["D"]
    if D not in XL:
        continue
    N = int(round((D - 2) / 2))
    M, ks, kt, steps, k0, K0 = r["M"], r["ks"], r["kt"], r["steps"], r["k0"], r["K0"]
    k1 = K1 if K1 is not None else k0
    today_h = full(ks)
    today = today_h + steps * full(kt)
    od = full(k0) + full(K0)
    lt = late(k0, N)
    b1 = band1(k0, k1)
    a_tot = od + lt + b1
    jt = 2 * (M + 1) * today_h
    ja = 2 * (M + 1) * (lt + b1)
    x2 = XL[D] ** 2
    tl = (1 - x2) / (1 + x2)
    rng = -N * math.log10(1 - tl)
    rec = dict(D=D, N=N, M=M, k0=k0, K0=K0, k1=k1, ks=ks, today=today, today_h=today_h, a_od=od, a_late=lt,
               a_band1=b1, ratio=today / a_tot, J_today=jt, J_a=ja, log10_range_a1=rng)
    wcol = ""
    if W_OD:
        wt, wa = W_OD * today, W_OD * od + lt + b1
        wjt, wja = W_OD * jt, 2 * (M + 1) * (W_OD * full(k0) + lt + b1)
        rec.update(lane=LANE, w=W_OD, w_today=wt, w_a=wa, w_ratio=wt / wa, w_J_today=wjt, w_J_a=wja, w_J_ratio=wjt / wja)
        wcol = f" {wt:.3e} | {wa:.3e} | {wt / wa:.1f} | {wjt:.3e} | {wja:.3e} | {wjt / wja:.1f} |"
    out.append(rec)
    print(f"| {D:.0f} | {N} | {M} | {k0} | {K0} | {k1} | {ks} | {today:.3e} | {od:.3e} | {lt:.3e} | {b1:.3e} | "
          f"{today / a_tot:.1f} | {jt:.3e} | {ja:.3e} | {rng:.1f} |" + wcol)
with open("cost_a_%s.json" % LANE if LANE else "cost_a.json", "w") as f:
    json.dump(dict(rows=out, k1_equals_k0=K1 is None, lane=LANE, w=W_OD, mutate=MUT), f, indent=1)
sys.exit(0 if ok else 1)
