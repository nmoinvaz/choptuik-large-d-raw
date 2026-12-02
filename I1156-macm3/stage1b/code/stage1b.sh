#!/bin/bash
# #1156 stage 1b: the double-double guard (ell_vac_dd.py) for gate G_b, control C_b, agreement A_b and the reported
# D 60 runs; main's code at D 4 and 14 for A_b. 4 lanes at nice 10, each run capped at 3600 s (and 3700 s by alarm).
{
cd "$HOME/Source/i1156-probe" || exit 1
PY=$HOME/venv-i358/bin/python
echo "stage1b start $(date -u '+%Y-%m-%d %H:%M:%S')"
dd1() {  # tag D dx [--f64]
  tag=$1 D=$2 dx=$3; shift 3
  perl -e 'alarm shift; exec @ARGV or die' 3700 nice -n 10 "$PY" stage1b/code/ell_vac_dd.py run "stage1b/runs/$tag" "$D" "$dx" "$@" \
    > "stage1b/runs/$tag.log" 2>&1
  echo "$tag exit $? $(date -u '+%H:%M:%S')"
}
main1() {  # tag D dx
  perl -e 'alarm shift; exec @ARGV or die' 900 nice -n 10 "$PY" code/vac_run.py matter "stage1b/runs/$1" "$2" "$3" \
    > "stage1b/runs/$1.log" 2>&1
  echo "$1 exit $? $(date -u '+%H:%M:%S')"
}
nice -n 10 "$PY" stage1b/code/ell_vac_dd.py selftest > stage1b/runs/selftest.log 2>&1; echo "selftest exit $?"
nice -n 10 "$PY" stage1b/code/ell_vac_dd.py selftest --mutate=prod > stage1b/runs/selftest_mutate.log 2>&1; echo "selftest_mutate exit $?"
( dd1 dd_D30_dx1e-4 30.068824 1e-4; dd1 dd_D30_dx4e-4 30.068824 4e-4; dd1 dd_D4_dx4e-4 4 4e-4; dd1 f64_D4_dx4e-4 4 4e-4 --f64 ) &
( dd1 dd_D40_dx1e-4 40.020065 1e-4; dd1 dd_D40_dx4e-4 40.020065 4e-4; dd1 dd_D14_dx4e-4 14 4e-4; dd1 f64_D14_dx4e-4 14 4e-4 --f64 ) &
( dd1 dd_D30_dx2e-4 30.068824 2e-4; dd1 dd_D40_dx2e-4 40.020065 2e-4; dd1 f64_D30_dx2e-4 30.068824 2e-4 --f64;
  dd1 f64_D30_dx4e-4 30.068824 4e-4 --f64; dd1 dd_D20_dx4e-4 20.043653 4e-4; dd1 f64_D20_dx4e-4 20.043653 4e-4 --f64 ) &
( main1 main_D4_dx4e-4 4 4e-4; main1 main_D14_dx4e-4 14 4e-4; dd1 dd_D60_dx4e-4 60.001952 4e-4; dd1 dd_D60_dx2e-4 60.001952 2e-4;
  dd1 f64_D30_dx1e-4 30.068824 1e-4 --f64; dd1 f64_D40_dx4e-4 40.020065 4e-4 --f64; dd1 f64_D40_dx2e-4 40.020065 2e-4 --f64 ) &
wait
echo "stage1b end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
