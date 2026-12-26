import sys, os
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s8/solver/inner_conv")
import ladder_n as L, ladder_low as W
src, dst, M, J = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
s = W.load(src); t = W.shape(s, M, J, s["a"]); L.write(dst, M, J, s["a"], t["w"], t["Y"], t["Z"])
