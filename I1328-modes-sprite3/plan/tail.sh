cd ~/rtc/q; export RAYON_NUM_THREADS=8 X=$HOME/rtc/rtshoot_poly
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
old="--kt=40 --plan_tol=1e-30"
m ../plan/solved_M48.rts --scan=-0.045,0.045,4
m ../d3003/solved_M64.rts --vectors=../d3003/r64.bin --refine=1 --out=../plan/r64_38.bin
m ../d3003/solved_M64.rts --vectors=../d3003/r64.bin --refine=1 --out=../plan/r64_30.bin $old
echo "tail done"
