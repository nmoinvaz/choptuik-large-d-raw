#!/bin/bash
# N 48 pilot chain of #1232: re-solve the N 32 state at 5+1i at N 48, then march to 2.9+1i and 2.5+1i with the Im legs.
# One thread, nice 10.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
cd /home/nathan/Source/i1232-dh370-work
date -u '+%F %H:%M:%S' > chain_N48_start.txt
$R $C/refine_c.py $S/inputs/march_N32_plain_adaptive_re5_D5_+1.npz 48 $S/march --dref 3.2 > $S/logs/refine_N48_5p1.log 2>&1
st=$(tail -1 $S/march/refine_c.jsonl | python3 -c "import sys,json; print(json.loads(sys.stdin.read())['status'])")
echo "refine status $st" >> $S/logs/refine_N48_5p1.log
if [ "$st" != floor ]; then date -u '+%F %H:%M:%S refine failed' > chain_N48_end.txt; exit 2; fi
$R $C/march_cut.py $S/march/refine_c_N48_D5_+1.npz $S/march --tag N48_cut --xs 2.9,2.5 > $S/logs/march_N48_cut.log 2>&1
echo "march exit $?" >> $S/logs/march_N48_cut.log
date -u '+%F %H:%M:%S end' > chain_N48_end.txt
