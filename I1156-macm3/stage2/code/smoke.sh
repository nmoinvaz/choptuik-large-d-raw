#!/bin/bash
# #1156 stage 2 smoke test (development, before the gate): compile, a short selftest, and coarse dx 2e-3 single
# evolutions in double-double against main's float64, at D 4 and 30.07. Not a gate quantity.
{
cd "$HOME/Source/i1156-probe/stage2" || exit 1
PY=$HOME/venv-i358/bin/python
EV=code/p358_evolve_v4.py
echo "smoke start $(date -u '+%Y-%m-%d %H:%M:%S')"
shasum -a 256 code/ell_collapse_dd.py matter_dd/ell_collapse.py $EV ../matter/ell_collapse.py
nice -n 10 "$PY" code/ell_collapse_dd.py selftest --n=3000 > smoke/selftest.log 2>&1; echo "selftest exit $?"
nice -n 10 "$PY" code/ell_collapse_dd.py selftest --n=3000 --mutate=prod > smoke/selftest_mut.log 2>&1; echo "selftest_mut exit $?"
for n in 2 28.068824; do
  for m in matter_dd ../matter; do
    tag=$(basename $m)_n$n
    /usr/bin/time -p nice -n 10 "$PY" $EV $m $n smoke/$tag --dx=2e-3 --single=1e-10,0.05,0.2 > smoke/$tag.log 2>&1
    echo "$tag exit $?"
  done
done
echo "smoke end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
