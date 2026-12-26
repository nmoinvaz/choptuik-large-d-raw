import sys
src, dst, M, J = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
t = open(src).read().split(); M0, J0, a = int(t[0]), int(t[1]), t[2]; n0, n = M0 + 1, M + 1; c = t[4:]; out = [f"{M} {J} {a}", t[3]]
for k in range(J + 1):
    for f in range(2):
        r = c[(2 * k + f) * n0:(2 * k + f + 1) * n0] if k <= J0 else []
        out += r + ["0"] * (n - len(r))
open(dst, "w").write("\n".join(out) + "\n")
