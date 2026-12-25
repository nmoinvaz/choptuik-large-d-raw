cd ~/Source/out-rtC; X=./rtshoot_ref; export RAYON_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m s2/s2_d8_M24.rts --box=0.04,2.5,-0.05,0.55
m got/d4_M24.rts --box=1.1,2.5,-0.05,0.55
m got/d4_M24.rts --box=0.05,1.1,-0.05,0.55
m s2/s2_d8_M24.rts --box=0.2031,0.2091,0.497,0.503
echo "box24 done $(date -u)"
