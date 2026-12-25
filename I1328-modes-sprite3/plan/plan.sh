cd ~/rtc/plan; export RAYON_NUM_THREADS=8 X=$HOME/rtc/new/shoot/target/quick/rtshoot
one() { f=$1; r=$2; shift 2; echo "== $f $r $* $(date -u +%H:%M:%S)"; $X modes $f --scan=$r "$@" | grep "scan\|values"; }
for a in d4_M16.rts d4_M24.rts s2_d8_M16.rts s2_d8_M24.rts s2_d12_M32.rts s1_d3003_M32.rts solved_M48.rts; do
  one $a 0.3,2.4,4
  one $a 0.3,2.4,4 --kt=60 --plan_tol=1e-34
  one $a 0.3,2.4,4 --kt=60 --plan_tol=1e-38
done
one s2_d12_M48.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-34
one s2_d12_M48.rts 0.3,2.4,4 --kt=60 --plan_tol=1e-38
one s2_d12_M48.rts 0.3,2.4,4 --kt=80 --plan_tol=1e-42
echo "plan done"
