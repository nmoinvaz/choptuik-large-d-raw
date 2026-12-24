import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import certify_M as CM
CM.START[5] = open("/home/nathan/Source/out-360s5/p_s2b.txt").read().strip().split(",")
ok = CM.start_check(5, mutate="--mutate" in sys.argv)
sys.exit(0 if ok else 1)
