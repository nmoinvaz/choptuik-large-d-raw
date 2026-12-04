#!/bin/bash
# item 1 controls: transpose mutation (point-based) and JD mutation on the regenerated adjoint
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-i800/bin/python
C=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/ctl1
cd $HOME/Source/choptuik-1158b7/solver/proof || exit 9
t0=$(date +%s)
( nice -n 10 $PY b7_adjoint.py check --adj=b7_adjoint_point.json --start=b7_box_point.json; echo "exit $?"
  nice -n 10 $PY b7_adjoint.py adjoint --box=b7_box_point.json --out=$C/b7_adjoint_point_mutT.json --mutate=transpose > $C/b7_adjoint_mutT.log 2>&1
  nice -n 10 $PY b7_adjoint.py check --adj=$C/b7_adjoint_point_mutT.json --start=b7_box_point.json --mutate=transpose; echo "exit $?"
  nice -n 10 $PY b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json --mutate=JD 2>&1 | tail -n 2; echo "exit $?" ) > $C/b7_checks.log 2>&1
echo "seconds=$(( $(date +%s)-t0 ))" > $C/done
