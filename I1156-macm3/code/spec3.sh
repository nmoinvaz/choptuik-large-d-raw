#!/bin/bash
# #1156: the spectrum instrument's must-fail control with the dissipation reversed explicitly (A(0) - K), scaled
# method, and the unchanged path at D 4 and 30 against specS_matter_dx4e-4_eps0.5.csv; nice 10, 2 at a time.
{
cd "$HOME/Source/i1156-probe" || exit 1
PY=$HOME/venv-i358/bin/python
echo "spec3 start $(date -u '+%Y-%m-%d %H:%M:%S')"
( nice -n 10 "$PY" code/spec_op.py matter runs/specS_planted_dx4e-4.csv 4,20.043653,30.068824,40.020065,60.001952 4e-4 \
    --planted > runs/specS_planted_dx4e-4.log 2>&1; echo "specS_planted exit $? $(date -u '+%H:%M:%S')" ) &
( nice -n 10 "$PY" code/spec_op.py matter runs/specS_recheck_dx4e-4.csv 4,30.068824 4e-4 \
    > runs/specS_recheck_dx4e-4.log 2>&1; echo "specS_recheck exit $? $(date -u '+%H:%M:%S')" ) &
wait
echo "spec3 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
