#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
HP=/Users/nathan/Source/choptuik-1129/hp
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
RS=$P/realstart
SRC=$RS/src
echo "jobZ10 start (the real start's frozen coordinates) $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
nice -n 15 $PY realstart.py fit $RS/guess_G1.npz --like=$S/states/D1000.npz --src=$SRC/release_ls_h23_D747.0000.npz,$SRC/release_ls_h23_D896.0000.npz > $RS/fit_G1.log 2>&1
echo "fit_G1 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
nice -n 15 $PY realstart.py fit $RS/guess_G1f.npz --like=$S/states/D1000.npz --src=$SRC/release_ls_h23_D747.0000.npz,$SRC/release_ls_h23_D896.0000.npz --f64=1 > $RS/fit_G1f.log 2>&1
echo "fit_G1f rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
nice -n 15 $PY realstart.py fit $RS/guess_G2.npz --like=$S/states/D1000.npz --src=$SRC/release_ls_h23_D622.0000.npz,$SRC/release_ls_h23_D747.0000.npz,$SRC/release_ls_h23_D896.0000.npz > $RS/fit_G2.log 2>&1
echo "fit_G2 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
for g in D1000_rerun:$S/states/D1000.npz G1:$RS/guess_G1.npz G1f:$RS/guess_G1f.npz G2:$RS/guess_G2.npz; do
  t=${g%%:*}; src=${g#*:}
  (cd $HP && nice -n 15 $PY join_start.py $src --xJ=0.7071067811865476 --out=$RS/${t}_zJ0.5.npz --ks2=120,240) > $RS/join_$t.log 2>&1
  echo "join_$t rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
done
nice -n 15 $PY realstart.py measure $RS/D1000_rerun_zJ0.5.npz $RS/G1_zJ0.5.npz $RS/G1f_zJ0.5.npz $RS/G2_zJ0.5.npz --json=realstart/measure.json > $RS/measure.log 2>&1
echo "realstart_measure rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
exit
}
