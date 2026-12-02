#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
HP=/Users/nathan/Source/choptuik-1129/hp
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
RS=$P/realstart
echo "jobZ11 start (join_start's step doubling on the guesses) $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
for t in G1 G2; do
  (cd $HP && nice -n 10 $PY join_start.py $RS/guess_$t.npz --xJ=0.7071067811865476 --h=0.5 --out=$RS/${t}h05_zJ0.5.npz --ks2=120,240) > $RS/join_${t}h05.log 2>&1
  echo "join_${t}h05 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
done
nice -n 10 $PY realstart_h.py --pairs=G1:$RS/G1_zJ0.5.npz:$RS/G1h05_zJ0.5.npz:$RS/join_G1.log:$RS/join_G1h05.log,G2:$RS/G2_zJ0.5.npz:$RS/G2h05_zJ0.5.npz:$RS/join_G2.log:$RS/join_G2h05.log > $RS/realstart_h.log 2>&1
echo "realstart_h rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
exit
}
