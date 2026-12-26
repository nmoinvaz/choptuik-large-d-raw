"""atest.py D M J FROM_STATE REF a...: one solve per a from FROM_STATE (re-expanded exactly), Delta minus REF"""
import math, os, subprocess, sys, time
from decimal import Decimal
sys.path.insert(0, "/Users/nathan/Source/out-1326s4low/dd/src/solver/inner_conv")
import series_low as S
from six_solve import load

D, M, J, src, ref = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], float(sys.argv[5])
for a in map(float, sys.argv[6:]):
    dst = f"check_D{D}_M{M}_J{J}_a{a:g}.txt"
    S.L.write(dst + ".in", M, J, a, *load(src, M, J, a))
    t = time.time()
    r = subprocess.run(["nice", "-n", "12", "/Users/nathan/Source/out-1326s4low/bin/ladder_newton_dd", dst + ".in", dst, str(Decimal(D) - 2), "0", "1", "20"], capture_output=True, text=True)
    print(r.stdout + r.stderr, end="")
    os.remove(dst + ".in")
    if r.returncode: print(f"RESULT D {D} M {M} J {J} a {a:g}: exit {r.returncode}, {time.time() - t:.0f} s", flush=True); continue
    w = S.L.read(dst)[3]
    print(f"RESULT D {D} M {M} J {J} a {a:g}: Delta {2 * math.pi / w:.12f}, miss {2 * math.pi / w - ref:+.2e}, {time.time() - t:.0f} s", flush=True)
