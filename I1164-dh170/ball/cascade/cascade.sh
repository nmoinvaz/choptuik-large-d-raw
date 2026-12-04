#!/bin/bash
# regenerate the readers of b5_bounds in the order of b8_chain_regen.sh, in the worktree, one process at nice 10
cd ~/Source/choptuik-1164/solver/proof || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=~/Source/choptuik-large-d/.venv/bin/python
t() { date -u +%H:%M:%S; }
echo "$(t) b5_jump"; nice -n 10 $PY b5_jump.py --json=b5_jump.json > b5_jump.log 2>&1; echo "exit $?"
echo "$(t) b5_threshold"; nice -n 10 $PY b5_threshold.py > b5_threshold.log 2>&1; rc=$?; echo "exit $rc" >> b5_threshold.log; echo "exit $rc"
for d0 in 1e6 1e7; do
  echo "$(t) b5_jump d0 $d0"; nice -n 10 $PY b5_jump.py --h8log=b8m_h8_K4_L73.89_d0_$d0.log --json=b5_jump_d0_$d0.json > b5_jump_d0_$d0.log 2>&1; echo "exit $?"
done
echo "$(t) b7_ift"; nice -n 10 $PY b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json --json=b7_ift.json > b7_ift.log 2>&1; echo "exit $?"
nice -n 10 $PY b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e7.json --mutate=JD > b7_ift_mutJD.log 2>&1; echo "exit $? (mutJD)"
nice -n 10 $PY b7_ift.py --adj=b7_adjoint.json --jump=b5_jump_d0_1e6.json > b7_ift_d0_1e6.log 2>&1; rc=$?; echo "exit $rc" >> b7_ift_d0_1e6.log; echo "exit $rc"
nice -n 10 $PY b7_ift.py --adj=b7_adjoint.json --jump=b5_jump.json > b7_ift_d0_0.log 2>&1; rc=$?; echo "exit $rc" >> b7_ift_d0_0.log; echo "exit $rc"
echo "$(t) done"
