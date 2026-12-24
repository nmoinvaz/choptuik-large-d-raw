import sys
sys.path.insert(0, r"D:/choptuik-s1zeros/solver/independent_second_zero")
import mpmath as mp
import lapl, planted, arc_family
mp.mp.dps = 60


def poles(c, L, M):
    p, q = mp.pade(c[:L + M + 1], L, M)
    r = mp.polyroots(q[::-1], maxsteps=300, extraprec=300)
    out = []
    for t in r:
        # residue as a measure of the pole's weight
        dq = mp.polyval([k * q[k] for k in range(len(q) - 1, 0, -1)], t)
        res = mp.polyval(p[::-1], t) / dq
        out.append((1 / t, abs(res)))
    return sorted(out, key=lambda z: (float(z[0].real)))


for name in sys.argv[1:]:
    if name == "data":
        sig = lapl.load_sigma(r"D:/choptuik-large-d-raw/I82-win2/sigF_w1.10_K45_J1500_p1280.json")[0]
    elif name == "arc":
        sig = arc_family.ArcBase().sigma(mp.mpf("1.10"), 22)
    elif name == "kummer":
        f = planted.Family("1.095")
        sig = f.sigma(mp.mpf("1.10"), 22)
    mp.mp.dps = 60
    c = lapl.laplace_coeffs(sig)
    for L, M in [(10, 11), (11, 11)]:
        print(name, f"Pade [{L}/{M}] poles in zeta = 1/t (|residue in t|):")
        print("   " + "  ".join(f"{complex(z):.3f}({float(a):.0e})" for z, a in poles(c, L, M)))
