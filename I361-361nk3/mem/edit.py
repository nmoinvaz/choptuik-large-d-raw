p = r"C:/Users/nathan/Source/choptuik-361nk3/solver/inner_conv/third_361_run.py"
s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"


def rep(old, new):
    global s
    old, new = old.replace("\n", nl), new.replace("\n", nl)
    assert s.count(old) == 1, old
    s = s.replace(old, new)


rep('''      --mutate=norefine stops at the float64 inverse, saves nothing and must exit 1
''', '''      --mutate=norefine stops at the float64 inverse, saves nothing and must exit 1.  The peak is six matrices of n^2
      doubles (21 GB at n 21,115) above the arrays that form DF
  third_361_run.py solve [--n=3000] [--mutate=ulp]
      `inverse`'s in-place solve against np.linalg.solve on a random system.  Exit 0 when the bits agree; --mutate=ulp
      moves one entry of the matrix by one ulp and must exit 1
''')
rep('''import ctypes
import inspect
''', '''import ctypes
import glob
import inspect
''')
rep('''def inverse(path, blk, kap, keep, mutate=None, show=True):''', '''def transpose_in_place(M, b=1024):
    for i in range(0, len(M), b):
        for j in range(i, len(M), b):
            upper = M[i:i + b, j:j + b].copy()
            M[i:i + b, j:j + b] = M[j:j + b, i:i + b].T
            M[j:j + b, i:i + b] = upper.T


def solve_in_place(M, B):
    """B <- M^-1 B for square C-ordered float64 M and B, destroying M: the dgesv of numpy's own OpenBLAS, which
    np.linalg.solve calls on copies of both.  Where numpy has no such library, np.linalg.solve itself"""
    found = glob.glob(os.path.join(os.path.dirname(np.__file__), "..", "numpy.libs", "*openblas64*"))
    if not found:
        print("  no OpenBLAS beside numpy: np.linalg.solve, three more matrices of memory", flush=True)
        B[...] = np.linalg.solve(M, B); return
    assert M.shape == B.shape and M.flags.c_contiguous and B.flags.c_contiguous and M.dtype == B.dtype == float
    transpose_in_place(M); transpose_in_place(B)                             # LAPACK reads columns
    n, info = ctypes.c_int64(len(M)), ctypes.c_int64(0); pivots = np.zeros(len(M), np.int64)
    data = lambda a: a.ctypes.data_as(ctypes.c_void_p)
    ctypes.CDLL(found[0]).scipy_dgesv_64_(ctypes.byref(n), ctypes.byref(n), data(M), ctypes.byref(n), data(pivots), data(B),
                                          ctypes.byref(n), ctypes.byref(info))
    assert info.value == 0, f"dgesv: info {info.value}"
    transpose_in_place(B)


def check_solve(n, mutate=None):
    rng = np.random.default_rng(3); M = rng.standard_normal((n, n)); B = rng.standard_normal((n, n))
    want = np.linalg.solve(M, B)
    if mutate == "ulp": M[n // 2, n // 3] = np.nextafter(M[n // 2, n // 3], 2.0)
    solve_in_place(M, B)
    differ = int((want != B).sum())
    print(f"solve: n {n}, entries that differ from np.linalg.solve in any bit: {differ} {'ok' if not differ else 'FAIL'}", flush=True)
    return 0 if not differ else 1


def inverse(path, blk, kap, keep, mutate=None, show=True):''')
rep('''        if worst > 0.5:
            R *= -1; R[np.diag_indices(n)] += 1; X = np.linalg.solve(R, X)
        R = None
''', '''        if worst > 0.5:
            R *= -1; R[np.diag_indices(n)] += 1; solve_in_place(R, X)
        R = None
''')
rep('''            A[rows], Al[rows] = md.two_sum(hi, lo + Al[rows])
    cols''', '''            A[rows], Al[rows] = md.two_sum(hi, lo + Al[rows])
        X = None                                                              # not held beside the next residual
    cols''')
rep('''    t = sub.add_parser("delta");''', '''    q = sub.add_parser("solve"); q.add_argument("--n", type=int, default=3000); q.add_argument("--mutate", default=None, choices=["ulp"])
    t = sub.add_parser("delta");''')
rep('''    if a.cmd == "delta": return''', '''    if a.cmd == "solve": return check_solve(a.n, a.mutate)
    if a.cmd == "delta": return''')
open(p, "w", encoding="utf-8", newline="").write(s); print("ok")
