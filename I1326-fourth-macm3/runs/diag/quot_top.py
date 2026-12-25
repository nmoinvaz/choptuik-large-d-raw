# quot_top.py IN.quot.json OUT.json [--top=33] [--mutate=pw] : the quotients of neighboring harmonic ratios continued past 23
# by ladder_start.py index's law q_j = q_(j-2) exp(pw log((j-2)^2/(j(j-4)))), pw from its quotient at 13
import json, sys
import numpy as np

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
t = json.load(open(pos[0]))
q = t["quotients"]
lg = lambda j: np.log((j - 2) ** 2 / (j * (j - 4)))
pw = np.log(q["13"][0]) / lg(13) * (1.01 if opt.get("mutate") == "pw" else 1.0)
off = max(abs(np.exp(pw * lg(j)) - q[str(j)][0]) for j in range(15, 24, 2))
print(f"pw {pw:.6f}; the law against the file's quotients 15 to 23: {off:.1e}")
if off > 1e-12:
    sys.exit("FAIL: not the law the file was made by")
for j in range(25, int(opt.get("top", 33)) + 1, 2):
    q[str(j)] = [float(np.exp(pw * lg(j))), 0.0]
json.dump(t, open(pos[1], "w"))
print("wrote " + pos[1] + "  " + " ".join(f"{j}: {q[str(j)][0]:.6f}" for j in (19, 21, 23, 25, 27, 29, 31, 33)))
