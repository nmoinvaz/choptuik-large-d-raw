import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import fixed_point_M as FPM
import certify_M2 as C2
NN = int(sys.argv.pop(1))
orig = FPM.run_M
def run_M(*a, **k):
    k["N_in"] = NN
    return orig(*a, **k)
FPM.run_M = run_M
sys.exit(C2.main())
