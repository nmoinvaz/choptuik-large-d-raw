"""Post-hoc, after the m463 reading (z-dependent). Is the time profile (the sequence over the 35 centres) of the rough part shared by the two
states, with only the entry vectors differing, F_rough = A(z) r(D)? For each block: d6 matrices (35 centres x 320 entries) of z65r and z66,
the top-r left singular space of one (eigenvectors of the 35x35 Gram matrix by la.eigh), and the share of the other's energy in it, against
the share in its own top-r space. Control: the second state's centres shifted by 8 (stencils with no point in common). No kernel.
    python3 -B -I post63.py [--selftest]"""
import sys, os, json, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cmp63 as C
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1274m/solver/proof"))
import la
CS = list(range(-17, 18))
RANKS = (1, 2, 3, 5)


def left(A, r):
    G = A @ A.T; G = G / np.abs(G).max()
    e = la.eigh(G, rtol=float("inf"))
    o = np.argsort(e.w)[::-1]
    return e.v[:, o[:r]], np.asarray(e.w)[o]


def share(S, B):
    return float(np.sum((S.T @ B) ** 2) / np.sum(B ** 2))


def read(A, B, sh):
    """A rows at centres CS[0..], B rows shifted by sh: the rows used are those present in both"""
    n = len(A) - abs(sh)
    a, b = (A[:n], B[sh:sh + n]) if sh >= 0 else (A[-sh:-sh + n], B[:n])
    out = {}
    for r in RANKS:
        Sa, _ = left(a, r); Sb, _ = left(b, r)
        out[r] = dict(a_in_b=share(Sb, a) / share(Sa, a), b_in_a=share(Sa, b) / share(Sb, b))
    return out


def planted(rng, shared):
    rows, ents, rk = len(CS), 320, 4
    T = rng.standard_normal((rows, rk)); T2 = T if shared else rng.standard_normal((rows, rk))
    return T @ rng.standard_normal((rk, ents)) * 1e-3, T2 @ rng.standard_normal((rk, ents)) * 1e-3


def selftest():
    rng = np.random.default_rng(5); ok = True
    for shared in (True, False):
        A, B = planted(rng, shared)
        r = read(A, B, 0)[3]; v = min(r["a_in_b"], r["b_in_a"])
        good = (v > 0.9) if shared else (v < 0.6)
        print(f"selftest planted {'shared time profile' if shared else 'independent time profiles'}, rank 3: ratio {v:.3f}: {'ok' if good else 'FAILED'}")
        ok &= good
    A, B = planted(rng, True)
    v = min(read(A, B, 8)[3].values())
    print(f"selftest planted shared profile, control shift 8, rank 3: ratio {v:.3f}: {'ok' if v < 0.6 else 'FAILED'}")
    ok &= v < 0.6
    return 0 if ok else 1


def main():
    v65 = os.path.expanduser("~/Source/i1274-scratch/m463_vectors"); v66 = os.path.expanduser("~/Source/i1274-scratch/m462_vectors")
    A, B = {}, {}
    for j in C.J:
        A[j] = C.load_sel(v65, C.jname65(j)); B[j] = C.load_sel(v66, C.jname66(j))
    res = {}
    print("block   rank | same centres: share of z65r in z66's space / of z66 in z65r's space | control, shift 8")
    for n in C.FIXED:
        D65 = np.array([C.to_float(C.stencil(A, c)[C.BPOS[n]]) for c in CS]); D66 = np.array([C.to_float(C.stencil(B, c)[C.BPOS[n]]) for c in CS])
        # scale each state's block to its own max so the Gram matrices are comparable
        D65 /= np.abs(D65).max(); D66 /= np.abs(D66).max()
        s, c8, c8m = read(D65, D66, 0), read(D65, D66, 8), read(D65, D66, -8)
        _, w65 = left(D65, 1); _, w66 = left(D66, 1)
        f = lambda w: " ".join(f"{x / w.sum():.2f}" for x in w[:6])
        print(f"{n}: Gram energy fractions z65r {f(w65)} | z66 {f(w66)}")
        for r in RANKS:
            print(f"   r={r}  {s[r]['a_in_b']:.3f} / {s[r]['b_in_a']:.3f}   | {c8[r]['a_in_b']:.3f} / {c8[r]['b_in_a']:.3f}   {c8m[r]['a_in_b']:.3f} / {c8m[r]['b_in_a']:.3f}")
        res[n] = dict(same={r: s[r] for r in RANKS}, shift8={r: c8[r] for r in RANKS}, shiftm8={r: c8m[r] for r in RANKS})
    json.dump(res, open(HERE + "/post63.json", "w"), indent=1)


if __name__ == "__main__":
    sys.exit(selftest() if "--selftest" in sys.argv else main())
