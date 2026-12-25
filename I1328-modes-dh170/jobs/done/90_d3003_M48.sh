a=box/solved_M48.rts
m $a --scan=-0.045,0.045,4 --plan_tol=1e-42
m $a --scan=0.7,0.7,1
m box/d4_M16.rts --scan=0.7,0.7,1 --kt=8 --plan_tol=1e-3
m box/d4_M16.rts --scan=0.7,0.7,1 --coarse=60,1e-38
echo "job done"
