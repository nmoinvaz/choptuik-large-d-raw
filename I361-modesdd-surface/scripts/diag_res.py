"""diag_res.py CENTER.json J M TJ: the exact modes 0, 1, 2 put into mode_second's float64 block (J, M) at the radial scaling TJ: |L v - i v| / |v|.
This is the truncation's (and the assembly's) error for a known eigenpair; an eigenvalue moves by about its condition number times it."""
import sys

import numpy as np

sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361msdd/solver/inner_conv")
import mode_second as S  # noqa: E402

path, J, M, tj = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
L = S.float_block(path, J, M, tj); F = S.fld(path); cf = S.closed_forms(F)
rho = F["rho"]; mu = np.arange(-M, M + 1, 2); n = len(mu); jr = np.repeat(np.arange(J + 1), n)
s = (2 * (jr + 1) / rho) ** 0.5; d = tj ** jr.astype(float)
for i, (h, k) in cf.items():
    v = np.concatenate([h[:J + 1, S.MF + mu].ravel() / d, k[:J + 1, S.MF + mu].ravel() / s / d])
    r = L @ v - i * v; part = lambda x: np.linalg.norm(x) / np.linalg.norm(v)
    N = len(jr)
    print(f"mode {i}: |L v - {i} v| / |v| = {part(r):.2e} (h rows {part(r[:N]):.1e}, k rows {part(r[N:]):.1e}); |v| of h {np.linalg.norm(v[:N]):.1e}, of k {np.linalg.norm(v[N:]):.1e}", flush=True)
    top = np.abs(r[:N]).reshape(J + 1, n)
    print("      h rows by power  " + " ".join(f"{top[k:k + 10].max():.1e}" for k in range(0, J + 1, 10)))
    print("      h rows by |mu|   " + " ".join(f"{top[:, np.abs(mu) == m].max():.1e}" for m in range(1, M + 1, 6)))
