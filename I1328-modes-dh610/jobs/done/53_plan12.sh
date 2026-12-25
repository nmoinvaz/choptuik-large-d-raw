b=s2/s2_d12_M48.rts
m $b --scan=0.95,1.15,5
m $b --scan=0.95,1.15,5 --kt=60 --plan_tol=1e-36
m $b --scan=0.95,1.15,5 --ks=160
m $b --scan=0.95,1.15,5 --kc=120
a=s2/s2_d12_M32.rts
m $a --scan=2.3,2.5,5 --kt=60 --plan_tol=1e-36
m $a --scan=2.3,2.5,5 --ks=160
m $a --scan=2.3,2.5,5 --kc=120
echo "job done"
