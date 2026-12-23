#!/bin/bash
# the weakest singular directions of the full system (harmonics to 13) at the second solution's states, D 360 to 250
{
HERE=D:/choptuik-large-d-raw/I1326-win2; cd C:/Users/nathan/Source/choptuik-second/hp || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
W=$HERE/walk3_second; mkdir -p $HERE/cond250
for s in D250/release_ls_h11_D250.0000 D250/release_ls_h13_D250.0000 D300/release_ls_h13_D300.0000 D360/release_ls_h13_D360.0000; do
  C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe -u form_s.py cond $W/$s.npz --kfreeze 13 --w 8 --w2 4 --iters 6 --forms S --segs state --threads 3 > $HERE/cond250/$(basename $s).log 2>&1
  echo "$s rc $? $(date -u +%H:%M:%S)" >> $HERE/cond250/run.log
done
echo done >> $HERE/cond250/run.log; exit
}
