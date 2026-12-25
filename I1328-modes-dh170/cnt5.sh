cd ~/Source/out-rtC; X=./rtshoot_st; export RAYON_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m got/d4_M16.rts --box=0.2,0.7,-0.05,0.55
m s2/s2_d8_M16.rts --box=0.05,1.4,-0.05,0.55
m s2/s2_d8_M24.rts --box=0.05,1.4,-0.05,0.55
m s2/s2_d8_M24.rts --box=1.4,2.2,-0.05,0.55
m s2/s2_d5_M24.rts --scan=0.05,2.05,41
m s2/s2_d5_M24.rts --box=0.05,2.0,-0.05,0.55
m got/d4_M24.rts --box=0.05,1.1,-0.05,0.55
m s2/s2_d4p13_M32.rts --scan=0.05,2.45,49
m s2/s2_d4p13_M32.rts --box=0.05,2.4,-0.05,0.55
echo "cnt5 done $(date -u)"
