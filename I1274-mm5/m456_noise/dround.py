# read-only: how much would Delta move if the solve read D as a double, and how does that sit against the measured d6
import csv, math
from decimal import Decimal
from fractions import Fraction
rows=[r for r in csv.DictReader(open("delta_main.csv")) if r["M"]=="320" and r["walk_chart"]=="1" and Decimal(r["D"])<Decimal("3.00963")]
rows.sort(key=lambda r:Decimal(r["D"]),reverse=True)   # high D first
D=[Fraction(Decimal(r["D"])) for r in rows]
Dl=[Decimal(r["D"]) for r in rows]
Dl_=[Fraction(Decimal(r["D"])) for r in rows]
Dl.reverse(); Dl_.reverse()
rows.reverse()                                          # ascending D
Dx=[Fraction(Decimal(r["D"])) for r in rows]
De=[Fraction(Decimal(r["Delta_hi"]))+Fraction(Decimal(r["Delta_lo"])) for r in rows]
n=len(rows); print("rows",n,"D",float(Dx[0]),float(Dx[-1]))
# first derivative by central difference of the exact decimals (no fit)
h=Fraction(3125,10**8)
def d1(i): return (De[i+1]-De[i-1])/(2*h)
for i in (1,n//2,n-2): print("i",i,"D",float(Dx[i]),"dDelta/dD",float(d1(i)))
# d2 growth, to see whether a fold is near
for i in (1,n//2,n-2): print("i",i,"d2Delta/dD2",float((De[i+1]-2*De[i]+De[i-1])/h/h))
# rounding of D to a double
r=[Fraction(float(x))-x for x in Dx]
print("double rounding of D, max |r|",float(max(abs(v) for v in r)))
# predicted Delta noise = Delta' * r, then its d6
coef=[(-1)**j*math.comb(6,3+j) for j in range(-3,4)]
print("n(1/d6 coefficient norm)",math.sqrt(sum(c*c for c in coef)))
pred=[d1(i)*r[i] for i in range(1,n-1)]
print("max predicted |dDelta| from double D",float(max(abs(v) for v in pred)))
# d6 of the measured Delta, and of the predicted noise, at centres
print("pt  D           d6(Delta)      d6(pred from D double)")
for c in range(3,n-3):
    m=sum(coef[j+3]*De[c+j] for j in range(-3,4))
    p=sum(coef[j+3]*d1(c+j)*r[c+j] for j in range(-3,4) if 1<=c+j<=n-2)
    print(f"{67-c:3d} {float(Dx[c]):.8f} {float(m): .3e} {float(p): .3e}")
