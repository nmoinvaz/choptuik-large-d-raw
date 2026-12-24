import sys, os
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import certify_M as CM
import certify_M2_fd as F
tol, n = float(sys.argv[1]), int(sys.argv[2])
CM.NUM_TOL, CM.NUM_N = tol, n
k, s, delta, out = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]
F.run_point(5, "data/A_M_refine_M5_s2b.json", True, k, s, delta, out, None)
