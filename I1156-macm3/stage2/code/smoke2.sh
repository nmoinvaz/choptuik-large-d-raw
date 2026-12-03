#!/bin/bash
# #1156 stage 2 smoke test 2 (development, before the gate): the rewritten module's selftest, coarse dx 2e-3 single
# evolutions in double-double against main's float64 at D 4 and 30.07, the same at 1 and 4 threads, and the profile.
{
cd "$HOME/Source/i1156-probe/stage2" || exit 1
PY=$HOME/venv-i358/bin/python
EV=code/p358_evolve_v4.py
mkdir -p smoke2
echo "smoke2 start $(date -u '+%Y-%m-%d %H:%M:%S')"
shasum -a 256 code/ell_collapse_dd.py matter_dd/ell_collapse.py
export NUMBA_NUM_THREADS=1
nice -n 10 "$PY" code/ell_collapse_dd.py selftest --n=20000 > smoke2/selftest.log 2>&1; echo "selftest exit $?"
nice -n 10 "$PY" code/ell_collapse_dd.py selftest --n=20000 --mutate=prod > smoke2/selftest_mut.log 2>&1; echo "selftest_mut exit $?"
for n in 2 28.068824; do
  nice -n 10 "$PY" $EV matter_dd $n smoke2/dd_n$n --dx=2e-3 --single=1e-10,0.05,0.2 > smoke2/dd_n$n.log 2>&1; echo "dd_n$n exit $?"
  NUMBA_NUM_THREADS=4 nice -n 10 "$PY" $EV matter_dd $n smoke2/dd4_n$n --dx=2e-3 --single=1e-10,0.05,0.2 > smoke2/dd4_n$n.log 2>&1; echo "dd4_n$n exit $?"
done
nice -n 10 "$PY" smoke/prof.py code ../matter > smoke2/prof1.log 2>&1; echo "prof1 exit $?"
NUMBA_NUM_THREADS=4 nice -n 10 "$PY" smoke/prof.py code ../matter > smoke2/prof4.log 2>&1; echo "prof4 exit $?"
echo "smoke2 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
