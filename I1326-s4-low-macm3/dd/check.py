"""check.py BIN D M J FROM_STATE [a] [full]: one solve from a given state, outside the walk's records; full re-expands to a with every power"""
import math, os, subprocess, sys, time
from decimal import Decimal
sys.path.insert(0, "/Users/nathan/Source/out-1326s4low/dd/src/solver/inner_conv")
import series_low as S

exe, D, M, J, src = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
a = float(sys.argv[6]) if len(sys.argv) > 6 else 0.07
dst = f"check_D{D}_M{M}_J{J}_a{a:g}.txt"
if len(sys.argv) > 7 and sys.argv[7] == "full":          # S.load keeps 60 powers only when a grows
    _, _, a0, w, Y, Z = S.L.read(src)
    g = w, S.L.fit(S.revar(Y, a0, a, J), M, J), S.L.fit(S.revar(Z, a0, a, J), M, J)
else:
    g = S.load(src, M, J, a)
S.L.write(dst + ".in", M, J, a, *g)
t = time.time()
r = subprocess.run(["nice", "-n", "12", exe, dst + ".in", dst, str(Decimal(D) - 2), "0", "1", "20", "1e-6"], capture_output=True, text=True)
print(r.stdout + r.stderr, end="")
os.remove(dst + ".in")
if r.returncode: sys.exit(r.returncode)
_, _, _, w, _, _ = S.L.read(dst)
print(f"D {D} M {M} J {J} a {a:g}: Delta {2 * math.pi / w:.12f}, {time.time() - t:.1f} s, exit 0")
