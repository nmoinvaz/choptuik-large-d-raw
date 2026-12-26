"""probe.py SOL D M A,... J,... STATE OUT: solve from STATE at each a and J, and print Delta, the J step and the coefficient at the top power"""
import sys, numpy as np
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-1326s89/solver/inner_conv")
import series_low_a as S, ladder_n as L

sol, D, M, As, Js, state, out = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), [float(v) for v in sys.argv[4].split(",")], [int(v) for v in sys.argv[5].split(",")], sys.argv[6], sys.argv[7]
W = S.Walk(out, sol, "C:/Users/nathan/Source/out-1326s89/bin/ladder_newton_e.exe", int(sys.argv[8]))
for a in As:
    src, last = state, None
    for J in Js:
        path, rec = W.solve(D, M, J, a, S.load(src, M, J, a))
        if path is None:
            print(f"a {a:g} J {J}: no solve, exit {rec['exit']}, {rec['seconds']:.0f} s", flush=True)
            break
        _, _, _, _, Y, _ = L.read(path)
        print(f"a {a:g} J {J}: Delta {rec['Delta']:.9f}" + (f"  J step {rec['Delta'] - last:+.1e}" if last else "") +
              f"  |Y_J| {np.abs(Y[-1]).max():.1e}  |Y_(J-40)| {np.abs(Y[-41]).max():.1e}  {rec['steps']} steps {rec['seconds']:.0f} s", flush=True)
        src, last = path, rec["Delta"]
