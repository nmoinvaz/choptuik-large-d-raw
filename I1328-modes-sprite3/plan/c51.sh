cd ~/rtc/plan; export RAYON_NUM_THREADS=8 X=$HOME/rtc/rtshoot_poly
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m solved_M48.rts --box=0.05,2.5,-0.02,0.52 --plan_tol=1e-42
m solved_M48.rts --scan=-0.045,0.045,4 --plan_tol=1e-42
echo "c51 done"
