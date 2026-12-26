"""pad.py IN OUT J: a state's text with the powers padded with zeros to J (all digits kept)"""
import sys, gzip
p, o, J = sys.argv[1], sys.argv[2], int(sys.argv[3])
t = (gzip.open(p, "rt") if p.endswith("gz") else open(p)).read().split(); M, J0 = int(t[0]), int(t[1]); K = (M + 1) // 2; n = 4 * K
b = t[4:4 + n * (min(J, J0) + 1)] + ["0"] * (n * max(0, J - J0))
open(o, "w").write(f"{M} {J} {t[2]}\n{t[3]}\n" + "\n".join(b) + "\n")
