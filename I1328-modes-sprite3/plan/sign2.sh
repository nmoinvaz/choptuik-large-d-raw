cd ~/rtc/q; export RAYON_NUM_THREADS=8 X=$HOME/rtc/new/shoot/target/quick/rtshoot
one() { f=$1; r=$2; shift 2; echo "== $f $r $* $(date -u +%H:%M:%S)"; $X modes $f --scan=$r "$@" | grep "scan\|values"; }
one e8_M64.rts -0.045,0.045,4
one e8_M64.rts -0.045,0.045,4 --kt=60 --plan_tol=1e-34
one e8_M64.rts -0.045,0.045,4 --kt=60 --plan_tol=1e-38
one e5_M64.rts -0.045,0.045,4 --kt=60 --plan_tol=1e-34
one e5_M64.rts -0.045,0.045,4 --kt=60 --plan_tol=1e-38
one e8_M96.rts -0.015,0.015,2 --kt=60 --plan_tol=1e-34
one e8_M96.rts -0.015,0.015,2 --kt=60 --plan_tol=1e-38
one e5_M96.rts -0.015,0.015,2 --kt=60 --plan_tol=1e-34
one e5_M96.rts -0.015,0.015,2 --kt=60 --plan_tol=1e-38
echo "sign2 done"
