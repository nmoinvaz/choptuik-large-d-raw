"""#1153 H2/H4: the centre block's residual at theta points shared by M 320 and the M 384 seed (k = 6m <-> j = 5m).
Usage: shared_pts.py SEED_F.npz M320_F.npz   (centre block = first 4 M entries, fields p m a c on theta_j = pi j / M)"""
import sys
import numpy as np

MS, MR = 384, 320
KS, JR = np.arange(0, MS, 6), np.arange(0, MR, 5)  # 64 shared points


def centre(f, M):
    return np.asarray(f[:4 * M]).reshape(4, M)


def planted():
    """a band-limited even function on both grids: values at the mapped points agree, and not with the map shifted by one"""
    th = lambda M: np.pi * np.arange(M) / M  # noqa: E731
    g = lambda t: sum(np.cos(2 * k * t) / (1 + k) for k in range(40)) + 0.3 * np.sin(2 * 7 * t) * 0  # even part only
    d = np.abs(g(th(MS))[KS] - g(th(MR))[JR]).max()
    ds = np.abs(g(th(MS))[KS + 1] - g(th(MR))[JR]).max()
    assert d < 1e-14 and ds > 1e-4, (d, ds)
    print(f"planted map control: shared points agree to {d:.1e}; shifted by one they differ by {ds:.1e}")


if __name__ == "__main__":
    planted()
    zs = np.load(sys.argv[1]); zr = np.load(sys.argv[2])
    S = centre(zs["Fh"] + zs["Fl"], MS); R = centre(zr["Fh"] + zr["Fl"], MR)
    print("field | max |seed| at shared pts | max |M320| at shared pts | max |seed - M320| at shared pts | max |seed| between | at idx 12 18 24 (seed; M320)")
    for f, nm in enumerate("pmac"):
        sh = S[f, KS]; rr = R[f, JR]; bt = np.delete(np.abs(S[f]), KS)
        print(f"{nm} | {np.abs(sh).max():.3e} | {np.abs(rr).max():.3e} | {np.abs(sh - rr).max():.3e} | {bt.max():.3e} | "
              + "; ".join(f"{S[f, k]:+.2e} {R[f, 5 * k // 6]:+.2e}" for k in (12, 18, 24)))
    d = max(np.abs(S[f, KS] - R[f, JR]).max() for f in range(4))
    print(f"CONTROL (3.028-type): max shared-point difference over all fields {d:.3e}: {'PASS' if d <= 1e-12 else 'FAIL'} (limit 1e-12)")
