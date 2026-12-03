#!/bin/bash
# #1156 stage 2, the code checks of the gate (#1156), before any guard or bisection: P2 the arithmetic, L2 the
# nonlinear code's near-vacuum guard against stage 1b's linear one, T2 one and four threads, A2 agreement with main's
# float64 at D 4 and 14; then s2_checks.py. macbook-air-m3, nice 10, at most 4 threads at a time, single evolutions
# capped at 1800 s by alarm.
{
cd "$HOME/Source/i1156-probe/stage2" || exit 1
PY=$HOME/venv-i358/bin/python
EV=code/p358_evolve_v4.py
O=checks
mkdir -p $O
echo "s2_checks start $(date -u '+%Y-%m-%d %H:%M:%S')"
shasum -a 256 code/ell_collapse_dd.py matter_dd/ell_collapse.py $EV ../matter/ell_collapse.py code/s2_checks.py code/s2_checks.sh
export NUMBA_NUM_THREADS=1
one() {  # tag matter_dir n amplitudes [env...]
  tag=$1 m=$2 n=$3 amps=$4; shift 4
  env "$@" perl -e 'alarm shift; exec @ARGV or die' 1800 nice -n 10 "$PY" $EV $m $n $O/$tag --dx=4e-4 --single=$amps \
    > $O/$tag.log 2>&1
  echo "$tag exit $? $(date -u '+%H:%M:%S')"
}
nice -n 10 "$PY" code/ell_collapse_dd.py selftest > $O/selftest.log 2>&1; echo "selftest exit $?"
nice -n 10 "$PY" code/ell_collapse_dd.py selftest --mutate=prod > $O/selftest_mutate.log 2>&1; echo "selftest_mutate exit $?"
one L2_dd matter_dd 28.068824 1e-10 NUMBA_NUM_THREADS=1 &
one L2_f64 matter_dd 28.068824 1e-10 ELL_DD_F64=1 &
one A2_dd_D4 matter_dd 2 1e-10,0.09,0.37 &
one A2_dd_D14 matter_dd 12 1e-10,0.0017,0.0066 &
wait
one L2_dd4 matter_dd 28.068824 1e-10 NUMBA_NUM_THREADS=4  # alone: four threads
one A2_main_D4 ../matter 2 1e-10,0.09,0.37 &
one A2_main_D14 ../matter 12 1e-10,0.0017,0.0066 &
one A2_mainmut_D4 ../matter 2 1.00001e-10,0.0900009,0.3700037 &
one A2_mainmut_D14 ../matter 12 1.00001e-10,0.001700017,0.006600066 &
wait
"$PY" code/s2_checks.py $O ../stage1b/runs/dd_D30_dx4e-4.json > $O/s2_checks.log 2>&1; echo "s2_checks.py exit $?"
echo "s2_checks end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
