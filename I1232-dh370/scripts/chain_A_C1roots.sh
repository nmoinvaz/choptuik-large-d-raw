#!/bin/bash
# A15 (criteria.md): the two N 32 roots at real D 5: |F| along the segment (b) and the N 48 refinement of each (c), after C1b frees its thread.
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
while [ "$(systemctl --user is-active i1232-c1b)" = active ]; do sleep 15; done
cd $S
date -u '+%F %H:%M:%S start' > logs/A_roots.log
REAL=inputs/march_N32_real_to5_D5_+0.npz
LAND=march/pts_A_C1_N32/D5.000000_+0.000000.npz
$R $C/seg_F.py $REAL $LAND --n 9 --dref 3.2 >> logs/A_roots.log 2>&1
for pair in real:$REAL land:$LAND; do
  nm=${pair%%:*}; st=${pair##*:}
  echo "refine N48 from $st" >> logs/A_roots.log
  $R $C/refine_c.py $st 48 march/roots_$nm --dref 3.2 >> logs/A_roots.log 2>&1
  echo "refine exit $? $(date -u +%T)" >> logs/A_roots.log
done
echo done >> logs/A_roots.log
