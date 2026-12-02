#!/bin/bash
# #1153 probe 1 on the Mac: one process, nice 10, one thread. The M 320 states at D 3.04335 (raw I343-win2) and
# 3.04315 (raw I945-win2), read by git show into the session's scratch inputs (arg 1); then 3.04335 with the equations
# at D + 1e-4, which must fail its end check.
{
PY=$HOME/venv-314/bin/python
P=$(cd "$(dirname "$0")" && pwd)
IN=$1
echo "p1 start $(date -u '+%Y-%m-%d %H:%M:%S')"
for D in 3.043350 3.043150; do
  nice -n 10 "$PY" "$P/p1_valley_profile.py" "$IN/lowD343_D${D}_M320.npz" "$P/../p1_D$D" > "$P/../p1_D$D.log" 2>&1
  echo "p1 D $D exit $? $(date -u '+%H:%M:%S')"
done
nice -n 10 "$PY" "$P/p1_valley_profile.py" "$IN/lowD343_D3.043350_M320.npz" "$P/../p1_D3.043350_mutate_shift" \
  --mutate=shift > "$P/../p1_D3.043350_mutate_shift.log" 2>&1
echo "p1 mutate exit $? $(date -u '+%H:%M:%S')"
exit
}
