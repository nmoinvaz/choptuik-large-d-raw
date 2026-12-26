"""pad.py IN OUT M J: the text state cut or padded to M and J, a unchanged (run with solver/inner_conv on PYTHONPATH)"""
import sys

import ladder_n as L

M0, J0, a, w, Y, Z = L.read(sys.argv[1]); M, J = int(sys.argv[3]), int(sys.argv[4])
L.write(sys.argv[2], M, J, a, w, L.fit(Y, M, J), L.fit(Z, M, J))
