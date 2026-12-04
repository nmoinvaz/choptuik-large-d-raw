#!/bin/bash
# the six new 1e-9 steps of step5_inventory, once each, with their dependency c1box_1e-9
S=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad
R=$HOME/Source/choptuik-large-d-raw/I1158-dh370/step5-1e9
PY=$HOME/Source/venv-i800/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
cd $HOME/Source/choptuik-1158s5/solver/proof || exit 9
$PY step5_run.py 2 --commit=wip/i1158-step5 --work=$S/s5_1e9work --raw=$R --py=$PY --jobs=1 \
  --only=c1kr_M3_1e-9,c1ctl_M3_1e-9,c1hier_M3_1e-9,c1hier_M3_1e-9_mut,c1rc_M3_1e-9,sc_M3_1e-9_rerun --with-deps
echo "done rc=$?"
