import sys, numpy as np
sys.path.insert(0, '/home/nathan/Source/choptuik-1326rt3/solver/inner_conv')
from conv_v import ConvV
from ladder_n import read, turn
src, D = sys.argv[1], float(sys.argv[2])
M, J, a, w, Y, Z = read(src)
s = ConvV(M, J, a, 1/(D-2))
x = s.pack(turn(Y, np.pi/2), turn(Z, np.pi/2), w)
r = np.abs(s.res(x)).max()
print(src.split('/')[-1], 'D', D, 'res', f'{r:.2e}', 'Delta', 2*np.pi/w)
if len(sys.argv) > 3: np.savez(sys.argv[3], M=M, J=J, a=a, e=s.e, x=x, D=D)
