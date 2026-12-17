#!/usr/bin/env python3
# m468 T1: is the rough part of F(z; D_j), D_j = D66 + j 2^-20, an oscillation in j? From the stored residual vectors, no kernel.
#   t1.py report [--v66 DIR] [--v65 DIR]       autocorrelation rho(k) and sign pattern of the stride-1 d6 along j, per state and block
#   t1.py --selftest [--mutate=d1|stride2|shuffle|sinphase]    the rules on planted data through the same code path
# The rules are registered in README.md (written before this file was run). d6 is exact (integers of 2^-400, as lscan.py).
# Exit codes of report: 0 ok (the readings are printed, they are not an exit code), 3 a planted reading or the pipeline check fails,
# 5 missing or non-finite vector, 6 a d6 at j = 0 does not reproduce m462's report.out.
import sys, os, math, argparse, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser("~")
sys.path.insert(0, os.path.join(HERE, "..", "m462_linescan"))
import lscan                                                     # to_int, to_float, IDX, FIXED, C6 (m462, raw c727007d0)

IDX, FIXED, C6 = lscan.IDX, lscan.FIXED, lscan.C6
J = list(range(-20, 21))
CENTRES = list(range(-17, 18))                                   # 35 centres, stride 1: taps j = c-3 .. c+3
NLAG = 12
SIGMA = [-0.857142857, 0.535714286, -0.238095238, 0.071428571, -0.012987013, 0.001082251]   # white input, stencil C6 (autocorr, k = 1..6)
W_BAND, W_TAIL = 0.25, 0.25
S_RHO1 = 0.5
O_RMS, O_REL = 0.2, 0.5
PGRID = np.arange(2.0, 60.0 + 1e-9, 0.05)
MUT = ""
V66 = os.path.join(HOME, "Source/i1274-scratch/m462_vectors")
V65 = os.path.join(HOME, "Source/i1274-scratch/m463_vectors")


def exact_sigma():
    c = np.array(C6, dtype=float)
    n = float(c @ c)
    return [float(np.dot(c[:-k], c[k:]) / n) for k in range(1, 7)]


def vec_path(vdir, series, j):
    if j == 0:
        return os.path.join(vdir, "k0.npz" if series == "f" else "g_z.npz")
    return os.path.join(vdir, f"{series}_{'m' if j < 0 else 'p'}{abs(j)}.npz")


def load_line(vdir, series):
    """41 exact-integer vectors restricted to the four fixed blocks: dict block -> list over j of object arrays"""
    out = {n: [] for n in FIXED}
    for j in J:
        p = vec_path(vdir, series, j)
        if not os.path.exists(p): raise FileNotFoundError(p)
        z = np.load(p)
        try:
            V = lscan.to_int(z["fh"], z["fl"])
        except ValueError:
            raise FloatingPointError(p)
        for n in FIXED: out[n].append(V[IDX[n]])
    return out


def planted_line(F):
    """F: (41, ne) floats -> the same structure as one block of load_line, through the same exact-integer path"""
    return [lscan.to_int(F[i], np.zeros(F.shape[1])) for i in range(F.shape[0])]


def d6_matrix(line, order=6):
    """line: list over j (41) of object arrays (ne,). -> (ne, 35) floats, exact stencil sum at stride 1 (mutation d1: first difference, stride2: stride 2)"""
    ne = len(line[0])
    if MUT == "d1": taps, coef = (0, 1), (-1, 1)
    elif MUT == "stride2": taps, coef = tuple(2 * t for t in range(-3, 4)), tuple(C6)
    else: taps, coef = tuple(range(-3, 4)), tuple(C6)
    cs = [c for c in CENTRES if abs(c) + 6 <= 20] if MUT == "stride2" else CENTRES      # stride 2 reaches j = c +- 6
    S = np.empty((ne, len(cs)))
    for ic, c in enumerate(cs):
        acc = None
        for t, cf in zip(taps, coef):
            jj = c + t - J[0]
            if not 0 <= jj < len(line): raise IndexError("stencil leaves the line")
            v = cf * line[jj]
            acc = v if acc is None else acc + v
        S[:, ic] = lscan.to_float(acc)
    return S


def autocorr(S, normalize=True):
    """pooled rho(k), k = 1..NLAG, over entries and centres; each centre divided by the block amplitude when normalize"""
    S = np.asarray(S, dtype=float)
    if MUT == "shuffle":
        rng = np.random.default_rng(7)
        S = S[:, rng.permutation(S.shape[1])]
    if normalize:
        E = np.sqrt((S ** 2).sum(axis=0))
        E[E == 0] = 1.0
        S = S / E
    nc = S.shape[1]
    den = (S ** 2).sum() / nc
    return np.array([((S[:, :-k] * S[:, k:]).sum() / (nc - k)) / den for k in range(1, NLAG + 1)])


def same_sign_fraction(S, remove_mean=False):
    S = np.asarray(S, dtype=float)
    if remove_mean: S = S - S.mean(axis=1, keepdims=True)
    p = S[:, :-1] * S[:, 1:]
    nz = p != 0
    return float((p[nz] > 0).mean())


def fit_period(rho):
    """best single-frequency fit cos(2 pi k / P) over the grid: -> (P, rms error)"""
    k = np.arange(1, NLAG + 1)
    fn = np.sin if MUT == "sinphase" else np.cos
    best = (None, math.inf)
    for P in PGRID:
        e = float(np.sqrt(np.mean((rho - fn(2 * math.pi * k / P)) ** 2)))
        if e < best[1]: best = (float(P), e)
    return best


def classify(rho):
    """-> (class, info). S, W, O or unclear, by the registered rules"""
    sg = np.array(exact_sigma())
    k = np.arange(1, NLAG + 1)
    white = np.concatenate([sg, np.zeros(NLAG - 6)])
    dev_head = float(np.abs(rho[:6] - sg).max())
    dev_tail = float(np.abs(rho[6:]).max())
    rms_white = float(np.sqrt(np.mean((rho - white) ** 2)))
    P, rms_fit = fit_period(rho)
    info = dict(dev_head=dev_head, dev_tail=dev_tail, rms_white=rms_white, P=P, rms_fit=rms_fit, rho1=float(rho[0]))
    if rho[0] >= S_RHO1: return "S", info
    if dev_head <= W_BAND and dev_tail <= W_TAIL: return "W", info
    if rms_fit < O_REL * rms_white and rms_fit < O_RMS: return "O", info
    return "unclear", info


def band_power(S):
    """pooled periodogram of the normalized d6 (35 centres, mean removed per entry), power fractions in period bands (printed, not read)"""
    S = np.asarray(S, dtype=float)
    E = np.sqrt((S ** 2).sum(axis=0)); E[E == 0] = 1
    S = S / E
    S = S - S.mean(axis=1, keepdims=True)
    n = S.shape[1]
    pw = (np.abs(np.fft.rfft(S, axis=1)) ** 2).sum(axis=0)[1:]
    per = n / np.arange(1, len(pw) + 1)
    bands = [("period > 16", per > 16), ("8..16", (per <= 16) & (per > 8)), ("4..8", (per <= 8) & (per > 4)), ("2..4", per <= 4)]
    tot = pw.sum()
    return {nm: float(pw[m].sum() / tot) for nm, m in bands}


# planted lines: 41 x 320, growth e^{0.097 j} as observed, a smooth polynomial part that d6 removes exactly
def planted(kind, seed=1, ne=320):
    rng = np.random.default_rng(seed)
    j = np.array(J, dtype=float)
    env = np.exp(0.097 * j)[:, None]
    smooth = 1e-3 * (1 + 0.3 * j + 0.02 * j ** 2)[:, None] * np.ones((1, ne))
    if kind == "white": F = smooth + env * 1e-6 * rng.standard_normal((41, ne))
    elif kind == "sin3.7":
        ph = rng.uniform(0, 2 * math.pi, ne)[None, :]
        F = smooth + env * 1e-5 * (np.cos(2 * math.pi * j[:, None] / 3.7 + ph) + 0.15 * rng.standard_normal((41, ne)))
    elif kind == "smoothgrow": F = smooth + 1e-6 * np.exp(0.3 * j)[:, None] * (1 + 0.2 * rng.standard_normal((1, ne)))
    else: raise ValueError(kind)
    return F


def summarize(S):
    rho = autocorr(S)
    cl, info = classify(rho)
    return dict(rho=rho, cls=cl, info=info, rho_raw=autocorr(S, normalize=False), ss=same_sign_fraction(S), ssm=same_sign_fraction(S, True), bp=band_power(S))


def selftest():
    res = {}
    exp = {"white": "W", "sin3.7": "O", "smoothgrow": "S"}
    for kind, want in exp.items():
        S = d6_matrix(planted_line_f(kind))
        r = summarize(S)
        res[kind] = r
        ok = r["cls"] == want
        extra = ""
        if kind == "sin3.7": extra = f" P = {r['info']['P']:.2f} (planted 3.70)"; ok = ok and abs(r["info"]["P"] - 3.7) <= 0.2
        if kind == "white": extra = f" max|rho - sigma| (k<=6) = {r['info']['dev_head']:.3f}"; ok = ok and r["info"]["dev_head"] <= 0.1
        print(f"  planted {kind:10s}: reads {r['cls']:7s} (want {want}) rho1 {r['rho'][0]:+.3f}{extra}: {'ok' if ok else 'FAIL'}")
        res[kind]["ok"] = ok
    return all(v["ok"] for v in res.values())


def planted_line_f(kind):
    return planted_line(planted(kind))


def main_report(a):
    ok_all = True
    try:
        lines = {"z66": load_line(a.v66, "f"), "z65r": load_line(a.v65, "g")}
    except FileNotFoundError as e:
        print("missing vector:", e); return 5
    except FloatingPointError as e:
        print("non-finite vector:", e); return 5
    # pipeline cross-check: n6.a d6 (stride 1, centre 0) max and 2-norm of z66 equal m462's report (9.730e-04, 2.404e-03)
    S0 = d6_matrix(lines["z66"]["n6.a"])
    ic0 = CENTRES.index(0)
    mx, l2 = float(np.abs(S0[:, ic0]).max()), float(np.sqrt((S0[:, ic0] ** 2).sum()))
    cross = abs(mx / 9.730e-04 - 1) < 2e-3 and abs(l2 / 2.404e-03 - 1) < 2e-3
    print(f"cross-check n6.a d6 at j = 0, stride 1: max {mx:.4e} (m462 9.730e-04), 2-norm {l2:.4e} (2.404e-03): {'ok' if cross else 'FAIL'}")
    if not cross: return 6
    out = {}
    for st, blocks in lines.items():
        print(f"\n== {st} ==")
        print("block   class    rho(1..12)                                                                                  same-sign  (mean removed)  best P (rms)")
        for n in FIXED:
            S = d6_matrix(blocks[n])
            r = summarize(S)
            out[(st, n)] = r
            rs = " ".join(f"{x:+.2f}" for x in r["rho"])
            print(f"{n:6s}  {r['cls']:7s}  {rs}   {r['ss']:.3f}      ({r['ssm']:.3f})        {r['info']['P']:.2f} ({r['info']['rms_fit']:.3f})")
        print("  unnormalized rho (supplementary):")
        for n in FIXED:
            r = out[(st, n)]
            print(f"    {n:6s} " + " ".join(f"{x:+.2f}" for x in r["rho_raw"]))
        print("  power fractions by period (supplementary, not read): ")
        for n in FIXED:
            bp = out[(st, n)]["bp"]
            print(f"    {n:6s} " + "  ".join(f"{k}: {v:.2f}" for k, v in bp.items()))
    print("\nwhite pattern sigma(1..6):", " ".join(f"{x:+.3f}" for x in exact_sigma()))
    summ = {f"{st}/{n}": dict(cls=r["cls"], rho=[float(x) for x in r["rho"]], P=r["info"]["P"], rms_fit=r["info"]["rms_fit"], same_sign=r["ss"], same_sign_mean_removed=r["ssm"], dev_head=r["info"]["dev_head"], dev_tail=r["info"]["dev_tail"]) for (st, n), r in out.items()}
    json.dump(summ, open(os.path.join(HERE, "t1_results.json"), "w"), indent=1)
    return 0


def main():
    global MUT
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="report")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutate", default="")
    ap.add_argument("--v66", default=V66)
    ap.add_argument("--v65", default=V65)
    a = ap.parse_args()
    MUT = a.mutate
    print("exact white-input sigma(1..6) from C6:", " ".join(f"{x:+.4f}" for x in exact_sigma()), "(registered: -0.857 0.536 -0.238 0.071 -0.013 0.001)")
    if a.selftest or a.cmd == "selftest":
        ok = selftest()
        if MUT:
            print(f"mutation {MUT}: planted truth {'still passes: the check cannot fail, EXIT 3' if ok else 'fails as it must'}")
            return 0 if not ok else 3
        return 0 if ok else 3
    if not selftest(): return 3
    return main_report(a)


if __name__ == "__main__":
    sys.exit(main())
