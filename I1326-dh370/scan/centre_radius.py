"""centre_radius.py STATE... [--n 50] [--mutate]: radius of convergence of the centre series (sigma / r, r the per-order
growth of the largest of two neighbouring orders over the last n orders), per field and harmonic of the tau grid.
Prints for each state the overall minimum (field, harmonic) and p's first harmonic. --mutate: r from the first n orders of
the last 2n instead of the last n (must change the radius)"""
import os, sys, json
os.environ.update(HP_EXACT_RECIP="1", HP_EXACT_DMAT="1", HP_HORIZON_RELAXED="1", OPENBLAS_NUM_THREADS="1")
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np
from hpkernel.driver import make_solver
from octo_corrector import load_o
import form_s as fs
import modecount_common as mc
args = [a for a in sys.argv[1:] if not a.startswith("--")]
n = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 50
if "--n" in sys.argv: args.remove(str(n))
mut = "--mutate" in sys.argv
names = ["p", "m", "a", "c"]
for path in args:
    z8, meta = load_o(path)
    M, nodes = int(meta["M"]), [float(x) for x in meta["nodes"]]
    D = float(meta["D_str"]); kc = int(meta["kc"]); kf = meta.get("kfreeze")
    zh, zl = (np.ascontiguousarray(v) for v in fs.form_a_dd(z8, meta))
    s = make_solver(D, M, nodes=nodes, kt=int(meta.get("kt", 36)), kc=kc, ks=int(meta["ks"]), threads=1, kfreeze=kf, horizon_alpha=0)
    C, sig = mc._series(s, zh, zl, 0)
    N = C.shape[0]
    k = np.arange(1, M, 2)
    W = np.exp(-1j * np.pi * np.outer(k, np.arange(M)) / M)
    H = np.einsum("hj,ofj->ofh", W, C)  # orders, fields, harmonics
    A = np.abs(H)
    E = np.maximum(A[1:], A[:-1])
    hi, lo = (N - 2 - n, N - 2 - 2 * n) if mut else (N - 2, N - 2 - n)
    ok = (E[lo] > 1e-250) & (E[hi] > 1e-250)
    r = np.where(ok, (E[hi] / np.where(ok, E[lo], 1)) ** (1.0 / n), np.nan)
    rad = sig / r
    big = A.max(axis=0)  # field, harmonic: largest term over orders
    best = np.nanargmin(np.where(big > 1e-12 * big.max(), rad, np.inf))
    f, h = np.unravel_index(best, rad.shape)
    out = dict(path=path.split("scan/full/")[-1], D=D, M=M, kc=kc, kf=kf, sigma=float(sig), orders=N, x1=nodes[0],
               radius_min=float(rad[f, h]), field=names[f], k=int(k[h]), p_k1=float(rad[0, 0]),
               p_k3=float(rad[0, 1]), a_k0=float(rad[2, 0]) if M else None, n=n,
               radius_med=float(np.nanmedian(rad)))
    print(json.dumps(out), flush=True)
