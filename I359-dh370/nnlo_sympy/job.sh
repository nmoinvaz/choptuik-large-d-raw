#!/bin/bash
# #359 item 1, run A: expand.py's general-beta NNLO (gauge f = const), as notes/SUPERCRITICAL.md section 9 states it.
{
cd /home/nathan/Source/choptuik-large-d-raw/I359-dh370/nnlo_sympy || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SRC=/home/nathan/Source/choptuik-large-d-359/solver/supercrit
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') host $(hostname) code $(git -C $SRC rev-parse --short HEAD)" > run_times.txt
{ /usr/bin/time -v timeout 8h $PY -u $SRC/expand.py 2 --norm=zero --fconst; echo "exit $?"; } > logs/expand_K2_zero_fconst.log 2> logs/expand_K2_zero_fconst.time
echo "end $(date -u '+%Y-%m-%d %H:%M:%S')" >> run_times.txt
exit
}
