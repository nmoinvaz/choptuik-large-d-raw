import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s5low/solver/inner_conv")
import ladder_n as L
src, dst, M, J = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
M0, J0, a, w, Y, Z = L.read(src)
L.write(dst, M, J, a, w, L.fit(Y, M, J), L.fit(Z, M, J))
