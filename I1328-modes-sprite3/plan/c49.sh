cd ~/rtc/plan; export RAYON_NUM_THREADS=8 X=$HOME/rtc/rtshoot_poly
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m solved_M48.rts --box=0.05,2.5,-0.02,0.52 --poly=40 --span=0.05,2.5 --plan_tol=1e-42
m solved_M48.rts --scan=-0.045,0.045,4 --plan_tol=1e-42
m ../q/e8_M64.rts --box=-0.06,0.42,-0.12,0.12 --poly=22 --span=-0.06,0.42
echo "c49 done"
