#!/usr/bin/env python3
"""#1153: t5's amplification / source rule for a Newton step, from saved states and a jac_diag output (no solve).

    python3 -I weak_rule.py START.npz POST.npz --lam 0.0078125 WEAK.npz F.npz [--out PREFIX] [--edge 0.9] [--max_dz 33.85150866914879]
    python3 -I weak_rule.py --selftest [--mutate=sq|edge|fp1]

dz = (POST - START) / lam over all unknowns (lo words included). WEAK.npz (jac_diag): sigma ascending, X (N, 8) unit columns. F.npz:
Fh, Fl of the start. Printed: sigma_min; the span share |P_X dz|^2 / |dz|^2 (squared, not the norm dz_overlap prints); the vectors' high-order
share (their p1 energy at k >= edge M over their p1 energy, pooled and per vector; harmonics of the first M entries, odd parity); F's
p1 energy (its first M entries, the centre block's p rows) by the 10 bins of M/10 and at k >= edge M, its share of |F|^2 and the block of
F's max; the harmonic coverage of each p1 piece (sum of harmonic energies over the squared norm, 1 when the parity is right).
Verdict (t5): AMPLIFICATION if span share >= 0.5 and high share >= 0.5; SOURCE if span share < 0.2 and F's high share >= 0.2; else MIXED.
--selftest plants three cases with known numbers (to 1e-9) and verdicts; --mutate=sq uses the norm for the span share, --mutate=edge moves
the edge to 0.8, --mutate=fp1 takes F's p1 energy from the last M entries instead of the first: each makes it fail (exit 1).
"""
import json
import os
import sys

import numpy as np

arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
sys.path.insert(0, os.path.expanduser(arg("--hp", "~/Source/choptuik-1153-nh/hp")))
from near_null import harmonics  # noqa: E402


def high(f, M, edge):
    """(energy at k >= edge M, total harmonic energy, |f|^2) of a p1-type piece"""
    h = harmonics(f, 1)
    e = np.array([v * v for v in h.values()]); ks = np.array(list(h))
    return float(e[ks >= edge * M].sum()), float(e.sum()), 2.0 * float(np.sum(f * f)) / M      # f = sum c_k cos(k theta): |f|^2 = (M/2) sum c_k^2


def verdict(span, hv, hf):
    if span >= 0.5 and hv >= 0.5:
        return "AMPLIFICATION"
    if span < 0.2 and hf >= 0.2:
        return "SOURCE"
    return "MIXED"


def analyse(dz, X, F, M, edge=0.9, mutate=""):
    c = X.T @ dz
    span = float(np.sum(c * c) / np.sum(dz * dz))
    if mutate == "sq":
        span = float(np.sqrt(span))
    per = [high(X[:M, j], M, edge) for j in range(X.shape[1])]
    hv_pool = sum(p[0] for p in per) / sum(p[1] for p in per)
    fp = F[len(F) - M - 1:len(F) - 1] if mutate == "fp1" else F[:M]
    fh, ft, f2 = high(fp, M, edge)
    return dict(span=span, hv=float(hv_pool), hv_each=[p[0] / p[1] if p[1] > 0 else float("nan") for p in per],
                cover_X=[p[1] / p[2] if p[2] > 0 else float("nan") for p in per], F_high=fh / ft if ft > 0 else float("nan"), F_cover=ft / f2 if f2 > 0 else float("nan"),
                F_p1_share=float(f2 / np.sum(F * F)), verdict=verdict(span, hv_pool, fh / ft if ft > 0 else 0.0))


def selftest(mutate):
    M, K = 64, 3
    N = 4 * M * (K + 1) + 1
    th = np.pi * np.arange(M) / M
    ok = True
    edge = 0.8 if mutate == "edge" else 0.9
    # columns 0-3: unit p1 pieces at k 63, 61, 59 (>= 0.9 M = 57.6) and 55 (0.86 M, above 0.8 M only); columns 4-7 carry no p1
    ks, w = [63, 61, 59, 55], [1.0, 1.0, 1.0, 1.0]
    X = np.zeros((N, 8))
    for j, (k, a) in enumerate(zip(ks, w)):
        X[:M, j] = np.sqrt(a) * np.cos(k * th) / np.linalg.norm(np.cos(k * th))
    for j in range(4, 8):
        X[M + 3 * j + 7, j] = 1.0
    X /= np.linalg.norm(X, axis=0)
    ok &= np.allclose(X.T @ X, np.eye(8), atol=1e-12)
    ok &= abs(analyse(X[:, 0], X, np.ones(N), M)["cover_X"][0] - 1) < 1e-9          # harmonic coverage 1 for a p1 piece
    hv_want = 0.75
    rng = np.random.default_rng(5)
    w_out = rng.standard_normal(N); w_out -= X @ (X.T @ w_out); w_out /= np.linalg.norm(w_out)

    def F_of(kh, kl, tail):
        F = np.zeros(N)
        F[:M] = np.cos(kh * th) * 0.5 + np.cos(kl * th)
        F[M:] = tail * rng.standard_normal(N - M)           # noise off p1, so the last M entries are not zero
        return F
    cases = [("A", 0.7, F_of(61, 9, 0.05), "AMPLIFICATION"),     # span 0.7, vectors 0.75 high (1.0 with the edge at 0.8)
             ("B", 0.1, F_of(61, 9, 0.05), "SOURCE"),            # span 0.1, F p1: 0.25/(0.25+1) = 0.2 high
             ("C", 0.4, F_of(61, 9, 0.05), "MIXED")]             # span 0.4 (norm 0.63)
    for name, sp, F, want in cases:
        cx = np.array([np.sqrt(sp) if j == 0 else 0.0 for j in range(8)])
        dz = X @ cx + np.sqrt(1 - sp) * w_out
        r = analyse(dz * 3.0, X, F, M, edge, mutate)
        fh_want = 0.25 / 1.25
        good = abs(r["span"] - sp) < 1e-9 and abs(r["hv"] - hv_want) < 1e-9 and abs(r["F_high"] - fh_want) < 1e-9 and r["verdict"] == want
        ok &= good
        print(f"case {name}: span {r['span']:.6f} (planted {sp}), high share {r['hv']:.6f} (planted {hv_want:.6f}), F high {r['F_high']:.6f} (planted {fh_want:.6f}), verdict {r['verdict']} (want {want}){'' if good else '  <- FAIL'}")
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'})")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    pa = [a for a in sys.argv[1:] if a.endswith(".npz")]
    lam, edge = float(arg("--lam")), float(arg("--edge", 0.9))
    z0, z1 = np.load(pa[0], allow_pickle=True), np.load(pa[1], allow_pickle=True)
    M = int(json.loads(str(z0["meta"]))["M"])
    dz = ((z1["zh"] - z0["zh"]) + (z1["zl"] - z0["zl"])) / lam
    wk, Fz = np.load(pa[2]), np.load(pa[3])
    X, sig = wk["X"], wk["sigma"]
    F = Fz["Fh"] + Fz["Fl"]
    r = analyse(dz, X, F, M, edge, mutate)
    mx = float(np.abs(dz).max())
    ref = arg("--max_dz")
    L = [f"# weak-vector rule: {os.path.basename(pa[0])} -> {os.path.basename(pa[1])}, lam {lam}, edge {edge} M, M {M}", "",
         f"max|dz| {mx:.10g}" + (f" against the logged {float(ref):.10g}: {'ok' if abs(mx - float(ref)) <= 1e-6 * float(ref) else 'MISMATCH'}" if ref else ""),
         f"sigma_0..3: {', '.join(f'{x:.4e}' for x in sig[:4])} (M 320, start: 7.249e-07, 8.199e-07, 8.258e-07, 1.290e-06)", "",
         f"span share |P_X dz|^2/|dz|^2 over the {X.shape[1]} weakest: **{r['span']:.4f}** (norm {np.sqrt(r['span']):.4f})",
         f"vectors' high-order share (p1 energy at k >= {edge} M, pooled): **{r['hv']:.4f}**; each: " + ", ".join(f"{x:.3f}" for x in r["hv_each"]),
         f"harmonic coverage of each vector's p1 piece (1 = parity right; 0 = no p1): " + ", ".join(f"{x:.3f}" for x in r["cover_X"]),
         f"F's p1 energy (first M entries) at k >= {edge} M: **{r['F_high']:.4f}**; harmonic coverage {r['F_cover']:.4f}; these entries hold {r['F_p1_share']:.4f} of |F|^2", "",
         f"**verdict: {r['verdict']}**"]
    nb = 10
    h = harmonics(F[:M], 1); tot = sum(v * v for v in h.values())
    L += ["", "F's p1 energy by order bin:", "", "| k range | share |", "|---|---|"]
    for b in range(nb):
        lo, hi = b * M // nb, (b + 1) * M // nb
        L.append(f"| {lo}-{hi - 1} | {sum(v * v for k, v in h.items() if lo <= k < hi) / tot:.4f} |")
    nbk = (len(F) - 1) // (4 * M)
    sp = np.abs(np.fft.rfft(F[:nbk * 4 * M].reshape(nbk * 4, M), axis=1)) ** 2
    ed = np.linspace(0, sp.shape[1], 6).astype(int)
    L += ["", "Addendum (not part of the rule): all of F, every block and field, rfft energy by fifth of the rfft index (low to high): " +
          ", ".join(f"{sp[:, ed[i]:ed[i + 1]].sum() / sp.sum():.4f}" for i in range(5))]
    bs = [float(np.sum(F[b * 4 * M:(b + 1) * 4 * M] ** 2) / np.sum(F * F)) for b in range(nbk)]
    L += ["", "F's squared norm by block (block 0 centre, block %d horizon): largest %s" % (nbk - 1, ", ".join(f"block {i} {bs[i]:.3f}" for i in np.argsort(bs)[::-1][:5]))]
    print("\n".join(L))
    out = arg("--out")
    if out:
        open(out + ".md", "w").write("\n".join(L) + "\n")
        json.dump(r, open(out + ".json", "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
