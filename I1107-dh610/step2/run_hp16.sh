#!/bin/bash
# #1107: fixed-e Newton at M 16 (jP 11 and jP 9) from hp's stored states, D 67.8 to 173.5 (raw T73, T75, T138-win2),
# x_m 0.6875 (the horizon series' radius falls to 0.51 at D 68 and 0.40 at D 173.5); the e > 0 points for the jump across e = 0; inputs extracted from the raw repository's objects into ~/i1107-in
{
cd /home/nathan/Source/choptuik-1107 || exit 1
O=/home/nathan/Source/raw-i1107/I1107-dh610/step2
IN=/home/nathan/i1107-in
RAW=/home/nathan/Source/choptuik-large-d-raw
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
mkdir -p $IN
git -C $RAW fetch -q origin main
LIST=""
for f in T73/t73/pin7_D67.7676.npz T75/pin7_D70.6318.npz T138-win2/chain/anm_pin3_D74.0000.npz \
         T138-win2/chain/anm_pin3_D80.0000.npz \
         T138-win2/chain/anm_pin3_D90.0000.npz T138-win2/chain/anm_pin3_D100.0000.npz \
         T138-win2/chain/anm_pin3_D112.0000.npz T138-win2/chain/anm_pin3_D125.0000.npz \
         T138-win2/chain/anm_pin3_D150.0000.npz \
         T138-win2/chain/anm_pin3_D173.5000.npz; do
  b=$(basename $f)
  git -C $RAW show origin/main:$f > $IN/$b || exit 1
  LIST="$LIST,$IN/$b"
done
LIST=${LIST#,}
git log --oneline -1
for J in 11 9; do
  $PY hp/i1107/negn_march.py hp $O/hp16j$J --state $LIST --M 16 --kc 260 --ks 200 --xm 0.6875 --jP $J \
    --tol 1e-24 --it 8 --procs 2 > $O/hp16j${J}.log 2>&1 &
done
wait
exit
}
