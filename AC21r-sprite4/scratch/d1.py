import sympy as sp
r,al,W,Z,S,T,q=sp.symbols('r alpha W Z S T q')
aW,bW=(1+2*al)/2,(1-al)/2
aZ,bZ=(1-al)/2,(1+2*al)/2
cWw,cWz=(1+al)/2,(1-al)/2
cZw,cZz=(1-al)/2,(1+al)/2
NW=-(r+aW*W+bW*Z)*W+al/2*Z**2
NZ=-(r+aZ*W+bZ*Z)*Z+al/2*W**2
DW=1+cWw*W+cWz*Z
DZ=1+cZw*W+cZz*Z
FW=NW*DZ; FZ=NZ*DW
sub={W:T+S,Z:T-S}
FS=sp.expand(((FW-FZ)/2).subs(sub)); FT=sp.expand(((FW+FZ)/2).subs(sub))
print("S' =",sp.collect(FS,S))
print("T' =",sp.collect(FT,S))
print("DW,DZ:",sp.expand(DW.subs(sub)),sp.expand(DZ.subs(sub)))
print("NW,NZ:",sp.collect(sp.expand(NW.subs(sub)),S),sp.collect(sp.expand(NZ.subs(sub)),S))
