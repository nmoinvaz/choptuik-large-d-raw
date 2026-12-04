"""Size of the change in the quad- and octo-double Newton and LU outputs between two builds, and each build's quad-double
output against its octo-double output at M 32.

    python3 -I lu_size.py NEW.npz OLD.npz [--inputs=jets_md680_inputs.npz] [--out=table.txt]
    python3 -I lu_size.py --selftest [--naive]

Inputs are `highm_check.py lu --arrays=` files (keys M/output/part). The difference of two outputs is the exact sum of
all their parts (math.fsum, correctly rounded, so no rounding of the parts enters it), taken per entry.

Units (each stated where quoted):
  u s    2^-212 times the largest |entry| of the same output (quad-double outputs), 2^-424 times it (octo-double
         outputs): the rounding of the path's own format at the output's own scale
  u S    the same unit at the scale of the state: 2^-212 (qd) or 2^-424 (octo) times the largest |z entry| of the input
         state at that M (--inputs, zh_M). Chosen after the first table was read: a converged residual or a Newton step
         is far smaller than the terms it cancels, so its own maximum is the wrong scale for it. Not a rule written
         before the data
  max, med, n   the exact maximum and the median of |difference| over the entries that differ, and their number; the
                maxima are exact maxima over entries, not a spread or an enclosure
The pairs of the second table compare the quad-double output of a build with the octo-double output of the same build
as truth: residual_q with residual_o, jacobian_q with jacobian_o, newton_q_dz with newton_o_dz, qlu_X with olu_X. The
octo solves' right-hand sides carry four more parts than the quad ones (1e-68 relative), which the table does not
remove. Exit 1 when the selftest's planted differences are not read as planted; with --naive (a plain float sum in place of
math.fsum) it must exit 1.
"""
import math
import sys

import numpy as np

UQ = 2.0**-212
UO = 2.0**-424
CHUNK = 200_000
NAIVE = "--naive" in sys.argv  # the selftest's control: a plain float sum must fail it


def exact_diff(A, B):
    """A, B: lists of arrays of one shape (the parts of two outputs) -> float64 array of the entries' exact differences,
    each rounded once. The entries whose parts are all equal are zero without a sum."""
    a = [np.asarray(p, dtype=np.float64).ravel() for p in A]
    b = [np.asarray(p, dtype=np.float64).ravel() for p in B]
    n = a[0].size
    d = np.zeros(n)
    ne = np.zeros(n, dtype=bool)
    for p in range(max(len(a), len(b))):
        x = a[p] if p < len(a) else 0.0
        y = b[p] if p < len(b) else 0.0
        ne |= x != y
    idx = np.flatnonzero(ne)
    for lo in range(0, len(idx), CHUNK):
        ii = idx[lo:lo + CHUNK]
        cols = [p[ii] for p in a] + [-p[ii] for p in b]
        rows = np.stack(cols, axis=1).tolist()
        d[ii] = [sum(r) for r in rows] if NAIVE else [math.fsum(r) for r in rows]
    return d


def size(d, B, unit):
    """max |d| / (unit * max |B head|), exact max and median |d| over the entries that differ, their number"""
    nz = d != 0
    s = float(np.abs(np.asarray(B[0], dtype=np.float64)).max())
    if not nz.any():
        return 0.0, 0.0, 0.0, 0, s
    ad = np.abs(d[nz])
    return float(ad.max()) / (unit * s) if s else math.inf, float(ad.max()), float(np.median(ad)), int(nz.sum()), s


def is_octo(name):
    return name.endswith("_o") or name.startswith("newton_o") or name.startswith("olu_")


def parts_of(z, M, name):
    out, i = [], 0
    while f"{M}/{name}/{i}" in z.files:
        out.append(z[f"{M}/{name}/{i}"])
        i += 1
    return out


def selftest():
    """planted: renormalized parts of one value give 0; a change of 2^-200 in the last quad part gives 2^-200;
    a change of 2^-424 in the octo part 7 is 1/3 u s (the largest entry is 3); a part of 0 against a missing part is read"""
    bad = 0
    a = [np.array([1.0, 3.0]), np.array([2.0**-60, 0.0]), np.zeros(2), np.zeros(2)]
    b = [np.array([1.0 + 2.0**-52, 3.0]), np.array([2.0**-60 - 2.0**-52, 0.0]), np.zeros(2), np.zeros(2)]
    d = exact_diff(a, b)
    ok = d.tolist() == [0.0, 0.0]
    print(f"renormalized parts: {d.tolist()} (want [0, 0]) {'ok' if ok else 'FAIL'}")
    bad += not ok
    c = [p.copy() for p in a]
    c[3][1] = 2.0**-200
    d = exact_diff(c, a)
    ok = d.tolist() == [0.0, 2.0**-200]
    print(f"planted 2^-200 in part 3: {d.tolist()} {'ok' if ok else 'FAIL'}")
    bad += not ok
    o = [p.copy() for p in a] + [np.zeros(2) for _ in range(4)]
    o2 = [p.copy() for p in o]
    o2[7][0] = 2.0**-424
    d = exact_diff(o2, o)
    ok = d.tolist() == [2.0**-424, 0.0] and size(d, o, UO)[0] == 1.0 / 3.0
    print(f"planted 2^-424 in octo part 7: {d.tolist()}, in u s: {size(d, o, UO)[0]:.4f} (want 1/3, the largest entry is 3) {'ok' if ok else 'FAIL'}")
    bad += not ok
    d = exact_diff(a, a + [np.zeros(2)] * 4)
    ok = d.tolist() == [0.0, 0.0]
    print(f"qd against the same value in eight parts: {d.tolist()} {'ok' if ok else 'FAIL'}")
    bad += not ok
    return 1 if bad else 0


def main():
    if "--selftest" in sys.argv:
        return selftest()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
    new, old = np.load(args[0]), np.load(args[1])
    S = {}
    if "inputs" in opt:
        zi = np.load(opt["inputs"])
        S = {M: float(np.abs(zi[f"zh_{M}"]).max()) for M in ("32", "48")}
    lines = []

    def emit(s=""):
        print(s, flush=True)
        lines.append(s)

    emit(f"NEW {args[0]}\nOLD {args[1]}\n")
    emit("Build against build: the NEW output minus the OLD output, in u s of the OLD output (2^-212 qd, 2^-424 octo)")
    emit(f"{'M':>3} {'output':18s} {'parts':>5} {'entries':>9} {'differ':>9} {'max |d|':>10} {'median |d|':>10} {'max in u s':>11} {'max |x|':>10} {'max in u S':>11}")
    Ms = sorted({k.split("/")[0] for k in new.files}, key=int)
    for M in Ms:
        names = sorted({k.split("/")[1] for k in new.files if k.split("/")[0] == M})
        for nm in names:
            A, B = parts_of(new, M, nm), parts_of(old, M, nm)
            if len(A) != len(B) or A[0].shape != B[0].shape:
                emit(f"{M:>3} {nm:18s} shapes differ: {len(A)} x {A[0].shape} against {len(B)} x {B[0].shape}")
                continue
            d = exact_diff(A, B)
            u = UO if is_octo(nm) else UQ
            r, mx, med, nd, s = size(d, B, u)
            emit(f"{M:>3} {nm:18s} {len(A):5d} {A[0].size:9d} {nd:9d} {mx:10.3g} {med:10.3g} {r:11.4g} {s:10.3g} {mx / (u * S[M]) if S else math.nan:11.4g}")
    emit("\nQuad-double output against octo-double output of the same build (M 32), in u s = 2^-212 max |octo entry|")
    emit(f"{'output':18s} {'qd parts':>8} {'differ':>9} {'max |d|':>10} {'median |d|':>10} {'max in u s':>11} {'max |x|':>10} {'max in u S':>11}")
    pairs = [("residual_q", "residual_o"), ("jacobian_q", "jacobian_o"), ("newton_q_dz", "newton_o_dz")]
    pairs += [(f"qlu_{t}{tr}", f"olu_{t}{tr}") for t in ("delta", "dir") for tr in ("", "_t")]
    for tag, z in (("NEW", new), ("OLD", old)):
        emit(f"{tag}:")
        for q, o in pairs:
            Q, O = parts_of(z, "32", q), parts_of(z, "32", o)
            if not Q or not O or Q[0].size != O[0].size:
                emit(f"  {q:16s} not comparable: {len(Q)} parts of {Q[0].shape if Q else None} against {len(O)} of {O[0].shape if O else None}")
                continue
            d = exact_diff(Q, O)
            r, mx, med, nd, s = size(d, O, UQ)
            emit(f"  {q:16s} {len(Q):8d} {nd:9d} {mx:10.3g} {med:10.3g} {r:11.4g} {s:10.3g} {mx / (UQ * S['32']) if S else math.nan:11.4g}")
    if "out" in opt:
        open(opt["out"], "w").write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
