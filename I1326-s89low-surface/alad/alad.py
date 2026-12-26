"""alad.py SOL D STATE a1,a2,... J M OUT: walks a state up in a at one D, each solve from the one before"""
import sys
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-1326s89/solver/inner_conv")
import series_low_a as S

sol, D, state, As, J, M, out = int(sys.argv[1]), sys.argv[2], sys.argv[3], [float(v) for v in sys.argv[4].split(",")], int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
W = S.Walk(out, sol, "C:/Users/nathan/Source/out-1326s89/bin/ladder_newton_e.exe", 2)
src = state
for a in As:
    path, rec = W.solve(D, M, J, a, S.load(src, M, J, a))
    print(f"D {D} M {M} J {J} a {a:g}: " + (f"Delta {rec['Delta']:.9f}" if path else f"no solve, exit {rec['exit']}") + f"  {rec['steps']} steps {rec['seconds']:.0f} s", flush=True)
    if not path: break
    src = path
