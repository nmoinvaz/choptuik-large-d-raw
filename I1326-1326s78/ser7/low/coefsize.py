import sys, numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_series as S
def sizes(path, win=3):
    z = np.load(path); s = S.ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); Y, Z, w = s.unpack(z["x"]); J = int(z["J"]); A = np.maximum(np.abs(Y), np.abs(Z))
    f = lambda k: A[k - win + 1:k + 1].max()
    return J, float(z["a"]), f(int(0.7 * J)), f(J)
if __name__ == "__main__":
    for p in sys.argv[1:]:
        J, a, s7, sJ = sizes(p); bad = sJ > 1e-2 and sJ > s7 / 10
        print(f"{p.split('/')[-1]:40s} J {J} a {a:.3f} size(0.7J) {s7:.2e} size(J) {sJ:.2e} {'REJECT' if bad else 'ok'}")
