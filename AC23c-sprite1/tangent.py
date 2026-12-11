"""Tangent of the branch {F(z = e^u, A, D) = 0 at alpha = 2} and the fold indicator, at stored points.
 J = [dF/dA, dF/du, dF/dD] (2 x 3, forward differences at the working precision); the fold of z(D) is where the 2 x 2 minor
 M = [dF/dA, dF/du] is singular (D stationary along the arc).  sine = |det M| / (|dF/dA| |dF/du|), the sine of the angle of its columns.
 usage: tangent.py PREC D u A [D u A ...]"""
import sys
sys.path.insert(0, '/home/sprite/wac23c/solver/harmony/brownian')
import math, flint
from flint import arb
import sp_bvp2 as B
prec = int(sys.argv[1]); flint.ctx.prec = prec
X = str(int(math.ceil(math.sqrt(2*prec*math.log(2) + 4) + 0.5)))
args = sys.argv[2:]
for k in range(0, len(args), 3):
    D, u, A = arb(args[k]), arb(args[k+1]), arb(args[k+2])
    h = arb(2)**(-prec//2)
    def F(A, u, D):
        P = B.Prob(D, X, '2', 26)
        return P.F(u.exp(), A, arb(2))
    f0 = F(A, u, D)
    cols = []
    for (dA, du, dD) in ((h, 0, 0), (0, h, 0), (0, 0, h)):
        f1 = F(A + dA, u + du, D + dD)
        cols.append(((f1[0] - f0[0])/h, (f1[1] - f0[1])/h))
    (a1, a2), (b1, b2), (c1, c2) = cols
    det = a1*b2 - a2*b1
    na, nb = (a1*a1 + a2*a2).sqrt(), (b1*b1 + b2*b2).sqrt()
    sine = abs(det)/(na*nb)
    # null vector with dD = 1: M (dA, du) = -J_D
    dA = -(c1*b2 - b1*c2)/det
    du = -(a1*c2 - a2*c1)/det
    # rank of J: the sines of the other two column pairs (a branch point needs all three to vanish)
    sAD = abs(a1*c2 - a2*c1)/(na*(c1*c1 + c2*c2).sqrt())
    suD = abs(b1*c2 - b2*c1)/(nb*(c1*c1 + c2*c2).sqrt())
    print('   sine(A,D) %s  sine(u,D) %s' % (sAD.str(4, radius=False), suD.str(4, radius=False)))
    print('D %s u %s |F| %s  sine(M) %s  det M %s  du/dD %s  dD/du %s  dA/du %s' % (
        D.str(10, radius=False), u.str(8, radius=False), max(abs(f0[0]), abs(f0[1])).str(3, radius=False),
        sine.str(4, radius=False), det.str(4, radius=False), du.str(6, radius=False), (1/du).str(6, radius=False), (dA/du).str(4, radius=False)), flush=True)
