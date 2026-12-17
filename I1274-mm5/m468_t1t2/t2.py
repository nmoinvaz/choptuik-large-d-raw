#!/usr/bin/env python3
# m468 T2: F(z66; D_j) on the m462 line with kt 48 against kt 36 (m462), from the stored residual vectors, no kernel.
#   t2.py report [--v48 DIR] [--v36 DIR]        the registered primary reading, the control, the supplementary remainder R_j = F36_j - F48_j
#   t2.py --selftest [--mutate=noq|nor21|noctl|nobit|samesrc]   the decision rule on planted data through the same code
# Rules registered in README.md before the run. d6 is exact (lscan.py, m462, raw c727007d0).
# Exit codes of report: 0 ok (the reading is printed), 3 pipeline (the j = 0 vector at kt 48 is not finite or equals kt 36's), 4 control,
# 5 missing or non-finite vector, 6 the kt 36 d6 does not reproduce m462's report.out.
import sys, os, math, argparse, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser("~")
sys.path.insert(0, os.path.join(HERE, "..", "m462_linescan"))
import lscan, dscan

IDX, FIXED, J = lscan.IDX, lscan.FIXED, lscan.J
PRIMARY = ["n6.a", "n6.c", "n7.p"]
Q_REM, Q_LO, Q_HI, R21_REM, R21_FAC = 1e-2, 0.5, 2.0, 5.0, 2.0
MUT = ""
V36 = os.path.join(HOME, "Source/i1274-scratch/m462_vectors")
V48 = os.path.join(HOME, "Source/i1274-scratch/m468_vectors")


def lines(vdir):
    miss = [dscan.vname("f", j) for j in J if not os.path.exists(os.path.join(vdir, dscan.vname("f", j) + ".npz"))]
    if miss or not os.path.exists(os.path.join(vdir, "ctl.npz")): raise FileNotFoundError(f"{vdir}: {miss}")
    P = {j: lscan.load_pair(vdir, dscan.vname("f", j)) for j in J}
    PC = lscan.load_pair(vdir, "ctl")
    try:
        V = {j: lscan.to_int(*P[j]) for j in J}
        VC = lscan.to_int(*PC)
    except ValueError:
        raise FloatingPointError(vdir)
    return P, PC, V, VC


def read_primary(a36, a48):
    """a36, a48: lscan.analyse outputs. -> (reading, rows). Registered rule on the blocks in PRIMARY, max norm, stride 1."""
    rows = {}
    for n in PRIMARY:
        d36, d48 = a36[n]["max"][0], a48[n]["max"][0]
        q = d48 / d36 if d36 > 0 else math.inf
        if MUT == "noq": q = 1.0
        rows[n] = dict(d36=d36, d48=d48, q=q, r36=a36[n]["R21"][0], r48=a48[n]["R21"][0], floor48=d48 < lscan.RFLOOR)
    low = [n for n in PRIMARY if rows[n]["q"] <= Q_REM]
    r21_ok = True if MUT == "nor21" else all(rows[n]["floor48"] or (rows[n]["r48"] is not None and rows[n]["r48"] >= R21_REM) for n in low)
    if len(low) >= 2 and r21_ok: return "remainder", rows
    same_q = all(Q_LO <= rows[n]["q"] <= Q_HI for n in PRIMARY)
    same_r = all(rows[n]["r36"] is not None and rows[n]["r48"] is not None and 1 / R21_FAC <= rows[n]["r48"] / rows[n]["r36"] <= R21_FAC for n in PRIMARY)
    if same_q and same_r: return "unchanged", rows
    return "between", rows


def planted_V(kind, seed=3):
    """dicts j -> object vector of length NTOT with the four rough blocks filled; kind: white36, smooth (kt 48 removes the rough part),
    same (kt 48 changes nothing), tenth (q = 0.1), lowrough (q = 1e-4 but still white)"""
    rng = np.random.default_rng(seed)
    j = np.array(J, dtype=float)
    env = np.exp(0.097 * j)[:, None]
    out = {}
    base = {n: 1e-6 * env * np.random.default_rng(seed + i).standard_normal((41, len(IDX[n]))) for i, n in enumerate(FIXED)}
    def build(f):
        F = np.zeros((41, dscan.NTOT))
        for n in FIXED: F[:, IDX[n]] = f(n)
        return {jj: lscan.to_int(F[i], np.zeros(dscan.NTOT)) for i, jj in enumerate(J)}
    if kind == "white36": return build(lambda n: base[n])
    if kind == "smooth": return build(lambda n: 1e-3 * (j / 20.0)[:, None] ** 7 * np.ones((1, len(IDX[n]))))
    if kind == "same": return build(lambda n: base[n] * (1 + 1e-3 * np.random.default_rng(99).standard_normal((41, len(IDX[n])))))
    if kind == "tenth": return build(lambda n: 0.1 * base[n])
    if kind == "lowrough": return build(lambda n: 1e-10 * np.random.default_rng(55).standard_normal((41, len(IDX[n]))) * env)
    raise ValueError(kind)


def selftest():
    lscan.MUT = ""
    a36 = lscan.analyse(planted_V("white36"))
    allok = True
    for kind, want in (("smooth", "remainder"), ("same", "unchanged"), ("tenth", "between"), ("lowrough", "between")):
        a48 = lscan.analyse(planted_V(kind if MUT != "samesrc" else "white36"))
        got, rows = read_primary(a36, a48)
        ok = got == want
        allok &= ok
        print(f"  planted kt 48 = {kind:9s}: q {rows['n6.a']['q']:.2e}, R21(48) {rows['n6.a']['r48']}, reads {got:9s} (want {want}): {'ok' if ok else 'FAIL'}")
    V = planted_V("white36")
    VC = dict(V)
    ctlv = lscan.to_int(np.where(np.arange(dscan.NTOT) == IDX["n6.a"][5], 1e-3, 0.0), np.zeros(dscan.NTOT))
    lscan.MUT = "noctl" if MUT == "noctl" else ""
    c = lscan.control(V, V[0] + ctlv)
    okc = c["ok_all"] and c["rise_all"] >= 10 and MUT != "noctl"
    print(f"  planted control: the j = 0 vector + 1e-3 at one entry: d6 rises x{c['rise_all']:.3g}: {'ok' if okc else 'FAIL'}")
    allok &= okc
    return allok


def report(a):
    try:
        P36, PC36, X36, XC36 = lines(a.v36)
        P48, PC48, X48, XC48 = lines(a.v48)
    except FileNotFoundError as e:
        print("missing vectors:", e); return 5
    except FloatingPointError as e:
        print("non-finite vector in", e); return 5
    print(f"vectors: 2 x (41 line vectors + ctl), all finite, {dscan.NTOT} entries each: ok")
    f0 = float(np.abs(P48[0][0] + P48[0][1]).max())
    same0 = lscan.identical(P48[0], P36[0]) if hasattr(lscan, "identical") else False
    print(f"pipeline: max abs F(z66; D66) at kt 48 = {f0:.4e} (kt 36: 2.745e-28); bit-identical to kt 36's j = 0 vector: {'YES' if same0 else 'no'}")
    if same0: return 3
    A36, A48 = lscan.analyse(X36), lscan.analyse(X48)
    # the kt 36 d6 must reproduce m462's report.out
    ok36 = abs(A36["n6.a"]["max"][0] / 9.730e-04 - 1) < 2e-3 and abs(A36["n6.a"]["l2"][0] / 2.404e-03 - 1) < 2e-3
    print(f"kt 36 n6.a d6 s=1 max {A36['n6.a']['max'][0]:.4e} (m462 9.730e-04), 2-norm {A36['n6.a']['l2'][0]:.4e} (2.404e-03): {'ok' if ok36 else 'FAIL'}")
    if not ok36: return 6
    f = lambda x: "floor" if x is None else f"{x:.3g}"
    print("\nd6 per block, centre j = 0 (max norm), kt 36 | kt 48, q = kt48/kt36 at s = 1, R21 = d6(s=2)/d6(s=1)")
    print(f"{'block':7s} {'kt36 s=1':>10s} {'kt36 s=2':>10s} {'kt36 s=4':>10s} | {'kt48 s=1':>10s} {'kt48 s=2':>10s} {'kt48 s=4':>10s} | {'q s=1':>9s} {'q s=2':>9s} {'q s=4':>9s} | {'R21 36':>7s} {'R21 48':>7s} {'R42 48':>7s}")
    others = sorted((n for n in IDX if n not in FIXED), key=lambda n: -A48[n]["max"][0])[:3]
    for n in FIXED + others:
        m36, m48 = A36[n]["max"], A48[n]["max"]
        q = [m48[k] / m36[k] if m36[k] > 0 else math.inf for k in range(3)]
        print(f"{n:7s} " + " ".join(f"{v:10.3e}" for v in m36) + " | " + " ".join(f"{v:10.3e}" for v in m48) + " | " + " ".join(f"{v:9.2e}" for v in q) +
              f" | {f(A36[n]['R21'][0]):>7s} {f(A48[n]['R21'][0]):>7s} {f(A48[n]['R42'][0]):>7s}" + ("   (largest other)" if n == others[0] else ""))
    wv = [max(A48[n]["max"][k] for n in IDX) for k in range(3)]
    print("whole vector max norm, kt 48: " + " ".join(f"{v:.3e}" for v in wv))
    reading, rows = read_primary(A36, A48)
    print("\nprimary reading (registered rule: remainder / unchanged / between):")
    for n, r in rows.items():
        print(f"  {n}: d6 kt36 {r['d36']:.3e}, kt48 {r['d48']:.3e}, q {r['q']:.3e}, R21 kt36 {f(r['r36'])}, kt48 {f(r['r48'])}")
    print(f"  READING: {reading}")
    # control: the j = 0 vector replaced by ctl's, kt 48
    c = lscan.control(X48, XC48)
    print(f"control (kt 48): whole-vector d6 at j = 0 rises x{c['rise_all']:.3g} with ctl's vector (need >= 10): {'ok' if c['ok_all'] else 'FAILED'}; the entry {c['label']}: x{c['rise_entry']:.3g}")
    rc = 0 if c["ok_all"] else 4
    # supplementary remainder R_j = F36_j - F48_j
    print("\nsupplementary: R_j = F36_j - F48_j, max norm per block")
    print(f"{'block':7s} {'|F36| j=0':>10s} {'|F48| j=0':>10s} {'|R| j=0':>10s} {'|R| j=-20':>10s} {'|R| j=+20':>10s} {'|F36| j=+20':>11s} | {'d6(R)':>10s} {'d6(F36)':>10s} {'d6(F48)':>10s}")
    supp = {}
    for n in FIXED + others[:1]:
        ix = IDX[n]
        mx = lambda V, j: float(np.abs(lscan.to_float(V[j][ix])).max())
        R = {j: X36[j] - X48[j] for j in J}
        dR = float(np.abs(lscan.d6_int(R, 0, 1)[ix]).max())
        row = dict(F36_0=mx(X36, 0), F48_0=mx(X48, 0), R_0=mx(R, 0), R_m20=mx(R, -20), R_p20=mx(R, 20), F36_p20=mx(X36, 20), d6R=dR, d6F36=A36[n]["max"][0], d6F48=A48[n]["max"][0])
        supp[n] = row
        print(f"{n:7s} {row['F36_0']:10.3e} {row['F48_0']:10.3e} {row['R_0']:10.3e} {row['R_m20']:10.3e} {row['R_p20']:10.3e} {row['F36_p20']:11.3e} | {row['d6R']:10.3e} {row['d6F36']:10.3e} {row['d6F48']:10.3e}")
    json.dump(dict(reading=reading, rows=rows, control=dict(rise_all=c["rise_all"], ok=bool(c["ok_all"])), supp=supp, f48_j0=f0,
                   blocks48={n: A48[n]["max"] for n in FIXED}, blocks36={n: A36[n]["max"] for n in FIXED}), open(os.path.join(HERE, "t2_results.json"), "w"), indent=1, default=str)
    return rc


def main():
    global MUT
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="report")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutate", default="")
    ap.add_argument("--v48", default=V48)
    ap.add_argument("--v36", default=V36)
    a = ap.parse_args()
    MUT = a.mutate
    if MUT == "nobit": lscan.MUT = "nobit"
    ok = selftest()
    if a.selftest:
        if MUT:
            print(f"mutation {MUT}: planted truth {'still passes: the check cannot fail, EXIT 3' if ok else 'fails as it must'}")
            return 3 if ok else 0
        return 0 if ok else 3
    if not ok: return 3
    return report(a)


if __name__ == "__main__":
    sys.exit(main())
