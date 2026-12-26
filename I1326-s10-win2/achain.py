"""achain.py SOL RUN D M J START FACTOR COUNT [J0]: continue in the map parameter, a_k = a_0 FACTOR^k, each solve from the one before (truncated to
J0 powers, then re-expanded); 1 thread.  Stops at the first failed solve"""
import os
import sys

sys.path.insert(0, "D:/choptuik-1326s10/solver/inner_conv")
import ladder_low as W
import ladder_ten as T

T.low_priority()
sol, run, D, M, J, start, factor, count, *rest = sys.argv[1:]; M, J, factor = int(M), int(J), float(factor); J0 = int(rest[0]) if rest else 150
os.makedirs(run, exist_ok=True); s = W.load(start); a0 = s["a"]; prev = None
for k in range(1, int(count) + 1):
    a = a0 * factor**k
    new = T.solve("D:/choptuik-1326s10-out/bin", run, sol, D, W.shape(W.shape(s, M, min(J0, J), s["a"]), M, J, a), 1)
    if new is None: sys.exit(1)
    print(f"RESULT D {D} M {M} J {J} a {a:.6g}: Delta {new['Delta']:.12f} omega {new['wd']:.20f} A {new['A']:.10f} decades {new['decades']:.0f} {new['seconds']:.0f} s"
          + ("" if prev is None else f"  change {T.change(new, prev):+.2e}"), flush=True)
    s = prev = new
