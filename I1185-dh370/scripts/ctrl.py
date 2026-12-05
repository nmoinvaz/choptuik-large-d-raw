"""control of #1185: the first la.polyfit call of the stage gets mult units of the row's last digit added to its middle value.
python ctrl.py K MULT STAGE   (cwd solver/inner_amp of the tree, data in place)"""
import os, runpy, sys
K, mult, stage = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
HERE = os.getcwd()
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "proof"))
import la
unit = 1e-10 if K == 22 else 1e-9
orig, st = la.polyfit, {"n": 0}


def wrap(x, y, deg, *a, **k):
    st["n"] += 1
    if st["n"] == 1:
        y = [float(v) for v in y]
        print(f"CONTROL: first la.polyfit call {x} {y} deg {deg}; middle {y[1]!r} -> {y[1] + mult * unit!r}", flush=True)
        y[1] += mult * unit
    return orig(x, y, deg, *a, **k)


la.polyfit = wrap
sys.argv = [f"planted_k{K}.py", stage]
runpy.run_path(f"planted_k{K}.py", run_name="__main__")
