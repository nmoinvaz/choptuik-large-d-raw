"""#1129, t5's item (i): judge the quad-double rule of ../README.md (written 14:59 UTC, before the runs) on ampl.py cmp
--json files.
    judge_qd.py N499.json N999.json REFCHK.json [--alt499=ALT.json] [--out=OUT.json]
    judge_qd.py --selftest [--mutate=thr]
N499.json / N999.json: 213 bits against the 326-bit reference to K = N (D 1e3, D 2000). REFCHK.json: the 326-bit run
against the 641-bit run at D 1e3 to K = N. --alt499: 213 against 641 bits at D 1e3 (judged instead when REFCHK fails).
rel(k) = largest over U, V, X, c, G of the per-field relative difference; eps_N = rel(N); u = 2^-213.
s(k) = least-squares slope of log10 rel over orders k-8..k; W = {k <= N : s(k) > 0.1}; G = sum of s over W (decades);
R = log10(eps_N/u) - G. G = c N^p through the two N; log10 eps(9999) = log10 u + max(R) + G(9999).
(A) eps_N(D 2000) <= 2.3e-26; (B) eps(9999) <= 2.3e-25. D 4000 is due only if (A) passes and the line in N for G puts
eps(9999) on the other side of the bar from the power law. Saturation (rel > 1e-3 anywhere) makes G and eps_N lower
bounds. Exit 0 when both pass, 1 otherwise; --selftest exits 0 iff the planted case is recovered (--mutate=thr counts
every order in W, and the selftest must FAIL).
Added 2026-11-30 16:20 UTC for the a = 8 runs (t5: the same rule at a new a): R uses each file's own u = 2^-bits (its
"bits" field, 213 when absent), so a 106-bit run at N 499 gives the same R; the prediction stays log10 2^-213 + max R +
G(9999), and (A) stays eps_N of the 213-bit run at D 2000."""
import sys
import json
import math

U213 = 2.0 ** -213
BAR, BAR10 = 2.3e-25, 2.3e-26
FIELDS = ("U", "V", "X", "c", "G")
MUT = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")


def slope(ys):
    n = len(ys)
    xm, ym = (n - 1) / 2, sum(ys) / n
    return sum((i - xm) * (y - ym) for i, y in enumerate(ys)) / sum((i - xm) ** 2 for i in range(n))


def window(lr, N):
    """lr[k] = log10 rel(k), k = 0..N: (G, W as a list of orders, s by order)"""
    s = {k: slope(lr[k - 8:k + 1]) for k in range(8, N + 1)}
    thr = -math.inf if MUT == "thr" else 0.1
    W = [k for k in s if s[k] > thr]
    return sum(s[k] for k in W), W, s


def analyse(cj):
    N = int(cj["K"])
    rel = [max(cj["rel"][nm][k] for nm in FIELDS) for k in range(N + 1)]
    floor = 1e-300
    lr = [math.log10(max(r, floor)) for r in rel]
    G, W, s = window(lr, N)
    eN = rel[N]
    u = 2.0 ** -int(cj.get("bits", 213))
    R = math.log10(eN / u) - G
    sat = max(rel) > 1e-3
    runs, cur = [], []
    for k in W:
        if cur and k != cur[-1] + 1:
            runs.append((cur[0], cur[-1]))
            cur = []
        cur.append(k)
    if cur:
        runs.append((cur[0], cur[-1]))
    return dict(N=N, bits=int(cj.get("bits", 213)), eps_N=eN, G=G, R=R, sat=sat, W_runs=runs, W_len=len(W), smax=max(s.values()),
                k_smax=max(s, key=s.get), lo_prec=cj.get("lo_prec"), ref_prec=cj.get("ref_prec"))


def predict(a1, a2, Nt=9999):
    N1, N2, G1, G2 = a1["N"], a2["N"], a1["G"], a2["G"]
    p = math.log(G2 / G1) / math.log(N2 / N1) if G1 > 0 and G2 > 0 else float("nan")
    c = G1 / N1 ** p
    Gp = c * Nt ** p
    beta = (G2 - G1) / (N2 - N1)
    Gl = G1 + beta * (Nt - N1)
    Rm = max(a1["R"], a2["R"])
    return dict(p=p, c=c, G_pow=Gp, G_line=Gl, R_max=Rm, log10_eps_pow=math.log10(U213) + Rm + Gp,
                log10_eps_line=math.log10(U213) + Rm + Gl)


def selftest():
    """planted: log10 rel = log10 u + 0.05 k below k1, then + 0.6 per order to N; G should be about 0.6 (N - k1)
    (the LSQ window smears the kink over 8 orders: tolerance 0.6 x 4.5); p recovered from planted G at two N"""
    ok = True
    for N in (499, 999):
        k1 = int(0.93 * N)
        lr = [math.log10(U213) + 0.05 * min(k, k1) + 0.6 * max(0, k - k1) for k in range(N + 1)]
        cj = dict(K=N, rel={nm: [10 ** v for v in lr] for nm in FIELDS})
        a = analyse(cj)
        want = 0.6 * (N - k1)
        good = abs(a["G"] - want) <= 0.6 * 4.5
        ok &= good
        print(f"selftest N {N}: G {a['G']:.2f}, planted {want:.2f}: {'PASS' if good else 'FAIL'}")
    a1, a2 = dict(N=499, G=10.0, R=1.0), dict(N=999, G=10.0 * 2 ** 1.5 * (999 / 998) ** 1.5, R=0.5)
    pr = predict(a1, a2)
    good = abs(pr["p"] - 1.5) < 1e-9
    ok &= good
    print(f"selftest power law: p {pr['p']:.12f}, planted 1.5: {'PASS' if good else 'FAIL'}")
    return ok


def main():
    if "--selftest" in sys.argv:
        ok = selftest()
        print("selftest:", "PASS" if ok else "FAIL", "(--mutate=%s)" % MUT if MUT else "")
        sys.exit(0 if ok else 1)
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    j1, j2, jr = (json.load(open(p)) for p in args)
    alt = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--alt499=")), None)
    a1, a2 = analyse(j1), analyse(j2)
    # the reference's own error at D 1e3
    Nr = int(jr["K"])
    ref_eN = max(jr["rel"][nm][Nr] for nm in FIELDS)
    ref_ok = ref_eN <= 1e-6 * a1["eps_N"]
    print(f"reference check (326 vs 641 at order {Nr}): {ref_eN:.3e} against 1e-6 eps_N = {1e-6 * a1['eps_N']:.3e}: "
          f"{'PASS' if ref_ok else 'FAIL'}")
    if not ref_ok:
        assert alt, "reference check failed: give --alt499 (213 against 641 bits at D 1e3)"
        ja = json.load(open(alt))
        Na = a1["N"]
        ja = dict(ja, K=Na, rel={nm: ja["rel"][nm][:Na + 1] for nm in FIELDS})
        a1 = analyse(ja)
        print("judging N 499 against 641 bits (--alt499)")
    for a in (a1, a2):
        print(f"N {a['N']}: eps_N {a['eps_N']:.3e} (x16 {16 * a['eps_N']:.3e}), bits {a['bits']}, log10 growth {math.log10(a['eps_N'] / 2.0 ** -a['bits']):.2f}, "
              f"G {a['G']:.2f} over {a['W_len']} orders {a['W_runs']}, R {a['R']:.2f}, largest s {a['smax']:.3f} at "
              f"k {a['k_smax']}{', SATURATED (lower bounds)' if a['sat'] else ''}")
    pr = predict(a1, a2)
    assert a2["bits"] == 213, "(A) is judged on the 213-bit run at D 2000"
    A = a2["eps_N"] <= BAR10
    B = pr["log10_eps_pow"] <= math.log10(BAR)
    sides = (pr["log10_eps_pow"] <= math.log10(BAR)) != (pr["log10_eps_line"] <= math.log10(BAR))
    d4000 = A and sides
    print(f"(A) eps_N at D 2000 {a2['eps_N']:.3e} <= {BAR10:.1e}: {'PASS' if A else 'FAIL'} (x16: "
          f"{16 * a2['eps_N']:.3e})")
    print(f"(B) G = {pr['c']:.4g} N^{pr['p']:.3f}: G(9999) {pr['G_pow']:.1f}, max R {pr['R_max']:.2f}, eps(9999) "
          f"1e{pr['log10_eps_pow']:.1f} against {BAR:.1e}: {'PASS' if B else 'FAIL'}; line in N: G(9999) "
          f"{pr['G_line']:.1f}, eps 1e{pr['log10_eps_line']:.1f}")
    print(f"D 4000 due: {'yes' if d4000 else 'no'}; quad-double: {'VIABLE' if A and B else 'OUT'}")
    o = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--out=")), None)
    if o:
        with open(o, "w") as f:
            json.dump(dict(a499=a1, a999=a2, pred=pr, ref_check=dict(rel_N=ref_eN, ok=ref_ok), A=A, B=B,
                           d4000=d4000, viable=A and B), f, indent=1)
    sys.exit(0 if A and B else 1)


if __name__ == "__main__":
    main()
