# usage: solve_d2.py D...   (as solve_d.py but only M 25 J 160, and each result joins the known states)
# was: solve_d.py D...   the walk's steps of ladder_nodes.py (M 25 J 160, M 33 J 160, M 33 J 200) at each D, from the four nearest stored nodes
import glob, os, re, sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1331rates/solver/inner_conv")
import numpy as np
import ladder_low as W
W.EXE = "/home/nathan/Source/out-1331rates/ser/lnn8x"
W.L.growth = lambda line: 0.0
W.D_of = lambda x: "inf" if x == 0 else f"{2 + 1 / x:.8g}"
HERE = "/home/nathan/Source/out-1331rates/ser"
known = {}
for p in glob.glob(f"{HERE}/s2_D*_J200.txt"):
    m = re.search(r"_D([0-9.]+)_J200", p)
    if m and m[1] not in sys.argv[1:] and "20.0436" not in m[1]:
        known[W.x_of(m[1])] = p
a = 0.08
os.makedirs(f"{HERE}/work", exist_ok=True)
for D in sys.argv[1:]:
    x = W.x_of(D)
    near = sorted(sorted([u for u in known if u > 0.015], key=lambda u: abs(u - x))[:4])
    g = W.guess([(u, W.shape(W.load(known[u]), 25, 160, a)) for u in near], x)
    for M, J in ((25, 160),):
        s = W.solve(f"{HERE}/work", "2", x, W.shape(g, M, J, a))
        if s is None:
            sys.exit(f"D {D}: no solve at M {M} J {J}")
        g = s
    print("Delta", 2 * np.pi / s["w"], "state", s["base"], flush=True)
    known[x] = s["base"] + ".txt"
