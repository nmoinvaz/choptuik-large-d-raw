#!/bin/bash
# #1146: take D 50000 h19 pending step (dDelta -4.11e-26) that release_ls left untaken under --ddelta 1e-25: the h23
# stage rerun from the released h23 state with --ddelta 1e-30, the far point own code, kernel and flags otherwise.
{
O=~/Source/i1146-h19fix; TL=~/Source/choptuik-large-d-raw/I1098-mm5/ladder/D50000/tail
MC=~/Source/i1159-step5-out/MC.log; SC=~/Source/choptuik-large-d-raw-1163/I1163-mm5/stageC/D50000/step_run.log
true
echo "$(date -u "+%F %T") start (waited for MC and #1163 stage C)"
cp $TL/release_ls_h23_D50000.0000.npz $O/start_h23_D50000.0000.npz
[ -s $TL/release_ls_h23_D50000.0000_pc.npz ] && cp $TL/release_ls_h23_D50000.0000_pc.npz $O/start_h23_D50000.0000_pc.npz
shasum -a 256 $O/start_h23_D50000.0000*.npz
OUT=/Users/nathan/Source/choptuik-large-d-raw-1163/I1146-mm5/h19fix2; mkdir -p $OUT
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=/Users/nathan/Source/site_A_d50k
cd /Users/nathan/Source/choptuik-nk/hp || exit 1
git log --oneline -1
nice -n 10 timeout 12h /Users/nathan/venv-314/bin/python -u form_s.py release_ls $O/start_h23_D50000.0000.npz $OUT --harm 19,21,23 --kmax 23 --jac_by 19:qq,21:qq,23:qq --res od --inner nk --target nk --tol 1e-48 --tol_h 1e-44 --ddelta 1e-30 --threads 6 --outer 3 --inner_chord 0 --commit 16166226
echo "h19fix rc $? $(date -u "+%F %T")"
} > ~/Source/i1146-h19fix/run.log 2>&1
exit
