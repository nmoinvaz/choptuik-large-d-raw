import sympy as sp
r, al, S, T, y, tau = sp.symbols('r alpha S T y tau')
W, Z = sp.symbols('W Z')
aW, bW = (1+2*al)/2, (1-al)/2
aZ, bZ = (1-al)/2, (1+2*al)/2
cWw, cWz = (1+al)/2, (1-al)/2
cZw, cZz = (1-al)/2, (1+al)/2
NW = -(r + aW*W + bW*Z)*W + al/2*Z**2
NZ = -(r + aZ*W + bZ*Z)*Z + al/2*W**2
DW = 1 + cWw*W + cWz*Z
DZ = 1 + cZw*W + cZz*Z
FW, FZ = NW*DZ, NZ*DW
sub = {W: T+S, Z: T-S}
FS = sp.expand(((FW-FZ)/2).subs(sub)); FT = sp.expand(((FW+FZ)/2).subs(sub))
print("FS =", sp.collect(FS, [S,T]))
print("FT =", sp.collect(FT, [S,T]))
# chart: y = 1/S, tau = T/S ; d/dpsi
# dy/dpsi = -FS/S^2 ; dtau/dpsi = FT/S - T FS/S^2
FSc = sp.expand(FS.subs({S:1/y, T:tau/y}))
FTc = sp.expand(FT.subs({S:1/y, T:tau/y}))
dy = -FSc*y**2
dtau = FTc*y - tau/y*FSc*y**2   # T FS /S^2 = tau/y * FSc * y^2
# multiply by y^2 (time rescale) ... check powers
dy = sp.expand(sp.simplify(dy)); dtau = sp.expand(sp.simplify(dtau))
print("dy/dpsi =", sp.collect(dy, y))
print("dtau/dpsi =", sp.collect(dtau, y))
