cd ~/rtc/q; export RAYON_NUM_THREADS=8 X=$HOME/rtc/rtshoot_fix
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
old="--kt=40 --plan_tol=1e-30"
m s2_d12_M48.rts --scan=0.95,1.15,3 $old
m s2_d12_M48.rts --scan=0.95,1.15,3
m e8_M64.rts --scan=-0.045,0.045,4
m e5_M64.rts --scan=-0.045,0.045,4
m e8_M96.rts --scan=-0.015,0.015,2
m e5_M96.rts --scan=-0.015,0.015,2
m ../plan/solved_M48.rts --scan=-0.045,0.045,4
m ../d3003/solved_M64.rts --vectors=../d3003/r64.bin --refine=1 --out=../plan/r64_38.bin
m ../d3003/solved_M64.rts --vectors=../d3003/r64.bin --refine=1 --out=../plan/r64_30.bin $old
echo "seq a done"
m ../plan/solved_M48.rts --box=0.05,2.5,-0.02,0.52
m ../plan/s1_d3003_M32.rts --box=0.05,2.5,-0.02,0.52
m e8_M64.rts --box=-0.06,0.42,-0.12,0.12
echo "seq c done"
m s2_d12_M48.rts --box=0.256,0.72,-0.05,0.55
m s2_d12_M48.rts --box=0.72,2.5,-0.05,0.55
m s2_d12_M48.rts --box=0.04,0.256,-0.05,0.55
echo "seq done"
