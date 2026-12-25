cd ~/rtc/q; export RAYON_NUM_THREADS=8 X=$HOME/rtc/new/shoot/target/quick/rtshoot
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
f="--kt=60 --plan_tol=1e-38"
m ../plan/solved_M48.rts --box=0.05,2.5,-0.02,0.52 $f
m s2_d12_M48.rts --box=0.72,2.5,-0.05,0.55 $f
m s2_d12_M48.rts --box=0.256,0.72,-0.05,0.55 $f
m s2_d12_M48.rts --box=0.04,0.256,-0.05,0.55 $f
echo "box3 done"
