# the state refused as solution 9 at D 78.3 followed up to D = infinity at M 25, J 210, in steps of x = 1/(D - 2)
import glob, os
import numpy as np
import ladder_low as W
N = os.environ["N"]; out = f"{N}/other9/walk"; os.makedirs(out, exist_ok=True)
first = [glob.glob(f"{N}/other9/D78.3027/s9x_D77_M49_J210_a0.028.txt")[0], glob.glob(f"{N}/nodes/s9n*/s9_D78.3027_M57_J250_a0.028.txt")[0]]
done = [(W.x_of(D), W.shape(W.load(p), 25, 210, 0.028)) for D, p in zip(("77", "78.3027"), first)]
x, dx = done[-1][0], 0.0006
while x > 0:
    xn = 0.0 if x - 1.3 * dx <= 0 else x - dx; g = W.guess(done, xn); s = W.solve(out, "9", xn, g)
    miss = 1 if s is None else max(abs(s["w"] - g["w"]) / s["w"], abs(abs(s["Y"][0, 0]) - abs(g["Y"][0, 0])) / abs(s["Y"][0, 0]))
    if miss > 0.004:
        print(f"D {W.D_of(xn)}: {miss:.1e} from the prediction, not taken", flush=True); dx = (x - xn) / 2
        if dx < 2e-5: break
        continue
    done.append((xn, s)); dx = (x - xn) * min(2.0, max(0.6, (0.001 / max(miss, 1e-12)) ** (1 / 3))); x = xn
print("DONE", flush=True)
