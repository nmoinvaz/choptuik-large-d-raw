#!/bin/bash
# after chain2: the control drop2 (F_{+-(M-2)} dropped) at M = 3, 5, 7 (run from this folder)
cd "$(dirname "$0")"
for m in 3 5 7; do bash run.sh ctl_M${m}_drop2 b5_numeric.py zmax --M=$m --kappas=0.3 --mutate=drop2; done
bash run.sh ctl_M1_drop2 b5_numeric.py zmax --M=1 --kappas=0.3 --mutate=drop2
echo "chain3 done $(date -u '+%Y-%m-%d %H:%M:%S')" >> chain3.log
