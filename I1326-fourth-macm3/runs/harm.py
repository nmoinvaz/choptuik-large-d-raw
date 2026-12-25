"""Harmonics of a form-S field sampled at theta_j = pi j / M: odd fields hold 1, 3, ..., M-1 and even fields 0, 2, ..., M."""
import numpy as np


def harm(f, odd):
    M = len(f)
    th = np.pi * np.arange(M) / M
    hs = range(1, M, 2) if odd else range(0, M + 1, 2)
    return {h: float(abs(np.exp(-1j * h * th) @ f) / M * (1 if h in (0, M) else 2)) for h in hs}


def is_odd(name):
    return name in ("p1", "mh", "p", "m") or name[-1] in "pm"


if __name__ == "__main__":
    import sys
    M = 48
    th = np.pi * np.arange(M) / M
    bad = 0
    for odd, h0 in ((True, 13), (False, 8)):
        got = harm(0.5 * np.cos((h0 + (2 if "--mutate=shift" in sys.argv else 0)) * th + 0.3), odd)
        ok = abs(got[h0] - 0.5) < 1e-12 and max(v for h, v in got.items() if h != h0) < 1e-12
        print(f"{'odd' if odd else 'even'} field, planted harmonic {h0}: {'PASS' if ok else 'FAIL'}")
        bad |= not ok
    sys.exit(bad)
