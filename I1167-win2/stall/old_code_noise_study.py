"""stall_noise.py: hp/stall_margin.py --selftest's relative errors over 60 realizations of the planted rounding (a hash of the state's bytes: z0 moved by
up to 2 ulp per entry), per quantity and kappa, then the two mutation controls with the bar as it is. Run from hp/ (cwd) in a venv with hpkernel."""
import os
import sys
sys.path.insert(0, os.getcwd())

import numpy as np

sys.argv = ["stall_margin.py"]
import stall_margin as SM  # noqa: E402

sig_w, c, eta = 1e-6, 1.0, 1e-20
p = SM.Planted([3.0, 1.0, 0.4, 0.1, 0.02, sig_w], c, 0.3 * sig_w ** 2 / c, eta)
z0 = p.zs + 1e-3 * p.V[:, 0] - 2e-3 * p.V[:, 1]
r = SM.margins(p, z0, np.zeros(p.size), k=2)[0][0]
print("the selftest's own realization, kappa 0.3, relative errors:", {k: f"{abs(r[k] - w) / abs(w):.2e}" for k, w in dict(sigma=sig_w, c=c, F0=p.b, kappa=0.3, theta=0.15).items()},
      "(the bar is 1e-6)")
rng = np.random.default_rng(11)
for kappa in (0.3, 2.5):
    E = {k: [] for k in ("sigma", "c", "F0", "kappa", "theta")}
    for t in range(60):
        p = SM.Planted([3.0, 1.0, 0.4, 0.1, 0.02, sig_w], c, kappa * sig_w ** 2 / c, eta)
        z0 = p.zs + 1e-3 * p.V[:, 0] - 2e-3 * p.V[:, 1]
        z0 = z0 + np.spacing(z0) * rng.integers(-2, 3, z0.size)
        r = SM.margins(p, z0, np.zeros(p.size), k=2)[0][0]
        for key, w in dict(sigma=sig_w, c=c, F0=p.b, kappa=kappa, theta=kappa / 2).items():
            E[key].append(abs(r[key] - w) / abs(w))
    print(f"kappa {kappa}: over 60 realizations, max relative error: " + ", ".join(f"{k} {max(v):.1e}" for k, v in E.items())
          + f"; theta above 1e-6 in {np.mean(np.array(E['theta']) > 1e-6):.0%}, F0 in {np.mean(np.array(E['F0']) > 1e-6):.0%}")
for mut in ("half_curv", "no_proj"):
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ok = SM.selftest(mut)
    fired = [l.strip() for l in buf.getvalue().splitlines() if "FIRE" in l]
    print(f"--mutate={mut}: selftest {'PASS (does not fire)' if ok else 'FAIL (fires)'}; the smallest deviation it causes: see the lines", len(fired))
    for l in fired[:3]:
        print("   ", l)
