"""copies of the solved M 32 states with hmob 0, for M 48"""
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
from octo_corrector import load_o, save_o
for kf, src in ((9, "D74_h9"), (11, "D74_k11_h11")):
    z, m = load_o(f"states/s7_36r/{src}.npz")
    print(src, "kf", m["kfreeze"], "solved", m["solved"], "Delta", sum(float(v[-1]) for v in z[:4]))
    save_o(f"states/s7_48/start_k{kf}.npz", z, dict(m, hmob=0.0))
