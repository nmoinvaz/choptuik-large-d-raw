#!/bin/bash
# #1129 measurement 3, K3: planted truth at N 124 and 499 for every finite a, value 1e-20 below b_0, and the sign control.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_f.txt; }
one() { # N a tag dps [extra]
  log plant_$3 start; nice -n 15 $PY band1_family.py plant $1 $2 fam_plant/ps_$3.npz --dps=$4 --small=1e-20 > fam_plant/plant_$3.log 2>&1; log plant_$3 "rc $? end"
  log check_$3 start; nice -n 15 $PY band1_family.py check fam_plant/ps_$3.npz --json=fam_plant/cs_$3.json > fam_plant/cs_$3.log 2>&1; log check_$3 "rc $? end"
}
for N in 124 499; do
  if [ $N = 124 ]; then D=700; else D=1500; fi
  for a in 0 1/4 1/2 1 2 4 16; do one $N $a N${N}_a${a//\//_} $D; done
done
log mut_N124_a1_2 start; nice -n 15 $PY band1_family.py check fam_plant/ps_N124_a1_2.npz --mutate=sign > fam_plant/cs_N124_a1_2_mut.log 2>&1; log mut_N124_a1_2 "rc $? end (must be 1)"
log mut_N499_a4 start; nice -n 15 $PY band1_family.py check fam_plant/ps_N499_a4.npz --mutate=sign > fam_plant/cs_N499_a4_mut.log 2>&1; log mut_N499_a4 "rc $? end (must be 1)"
log jobF0 done
exit
}
