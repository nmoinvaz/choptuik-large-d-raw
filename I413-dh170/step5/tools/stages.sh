#!/bin/bash
# the Mac's three calls, in order, nothing seeded; stops at the first call that exits non-zero only after all three have run
W=$HOME/Source/i413-x86
R=$HOME/Source/choptuik-large-d-raw/I413-dh170/step5
PY=$HOME/Source/venv-i413/bin/python
RR=$HOME/Source/choptuik-large-d-raw
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd $HOME/Source/i413-tools
run() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') call: $*" >> $R/calls.log; $PY run5.py "$@" --commit=ecf4904e135fe1b456e91698793a4de9314d8f55 --work=$W --raw=$R --py=$PY --jobs=1 --with-deps; echo "$(date -u '+%Y-%m-%d %H:%M:%S') call exit $?" >> $R/calls.log; }
run 2 --only=jump_M3,jump_M3_partial,jump_M3_coords,sc_lemmas_M3,sets_M3
run 3 --only=jump_M5,jump_M5_partial,jump_M5_coords,jump_M5_swap,sc_lemmas_M5 --rawrepo=$RR
run 2 --only=mutations_M_all
echo "$(date -u '+%Y-%m-%d %H:%M:%S') all three calls done" >> $R/calls.log
