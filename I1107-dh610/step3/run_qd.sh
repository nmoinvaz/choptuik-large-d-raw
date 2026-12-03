#!/bin/bash
# #1107 amendment 12: checks C3, C5, C4 of the mixed solver (negn_qd.py) with their controls, then, if every check
# passes and every control fails, the march from C5's root toward e = -0.065 with the turn; then the second points of
# C3 (D 100) and C5 (n = -72.3). Exit codes go to checks.txt.
{
cd /home/nathan/Source/choptuik-1107-qd/hp/i1107 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610/step3
O=$S/qd
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=$O/real_D16x.json
HP=/home/nathan/Source/raw-i1107/I1107-dh610/step2/hp16j11/pts
N56=$S/fix320/pts/fix3_0001_z0.npz
N72=$S/neg16j11/pts/fix1_0004_z0.npz
X="nice -n 10 $PY negn_qd.py"
mkdir -p $O || exit 1
git log --oneline -1 > $O/code.txt
rec() { echo "$1 exit $2 $(date -u '+%Y-%m-%d %H:%M')" >> $O/checks.txt; }
# C3 at D 67.8: the stored double-double root (x_m 0.6875, ks 200) against the mixed solver matched there
$X solve $O/c3 --state $HP/hp_152051_z0.npz --ks 200 --xm2 0.6875 --nin 0 --nout 12 --ref state --dbar 1e-18 \
  --procs 2 --tag c3_D67 > $O/c3_D67.log 2>&1; c3=$?; rec c3_D67 $c3
$X solve $O/c3 --state $HP/hp_152051_z0.npz --ks 200 --xm2 0.6875 --nin 0 --nout 12 --ref state --dbar 1e-18 \
  --procs 2 --it 2 --mutate qdstep --tag c3ctl_D67 > $O/c3ctl_D67.log 2>&1; c3c=$?; rec c3ctl_D67 $c3c
# C5 at n = -55.9 from (a)'s family state; its control judges the root against the series moved by 1e-6
$X solve $O/c5 --state $N56 --ks 320 --series $SER --dbar 1e-8 --procs 2 --tag c5_n56 > $O/c5_n56.log 2>&1; c5=$?
rec c5_n56 $c5
R56=$O/c5/pts/c5_n56_0000_z0.npz
$X solve $O/c5 --state $R56 --ks 320 --series $SER --dbar 1e-8 --judge_only --mutate series --tag c5ctl_n56 \
  > $O/c5ctl_n56.log 2>&1; c5c=$?; rec c5ctl_n56 $c5c
# C4 at C5's root, and its control (the centre rounded to double-double at x_c)
$X lift $O/c4 --state $R56 --ks 320 --procs 2 --tag c4_n56 > $O/c4_n56.log 2>&1; c4=$?; rec c4_n56 $c4
$X lift $O/c4 --state $R56 --ks 320 --procs 2 --mutate ddcentre --tag c4ctl_n56 > $O/c4ctl_n56.log 2>&1; c4c=$?
rec c4ctl_n56 $c4c
if [ $c3 = 0 ] && [ $c3c = 1 ] && [ $c5 = 0 ] && [ $c5c = 1 ] && [ $c4 = 0 ] && [ $c4c = 1 ]; then
  rec gate 0
  $X setup $O/march --state $R56 --ks 320 > $O/march.log 2>&1 || exit 1
  $X march $O/march --src start --ks 320 --series $SER --e_stop -0.065 --de 2.5e-4 --pdeg 3 --turn --procs 2 \
    --tag march >> $O/march.log 2>&1; rec march $?
else
  rec gate 1
fi
$X solve $O/c3 --state $HP/hp_102041_z0.npz --ks 200 --xm2 0.6875 --nin 0 --nout 12 --ref state --dbar 1e-18 \
  --procs 2 --tag c3_D100 > $O/c3_D100.log 2>&1; rec c3_D100 $?
$X solve $O/c5 --state $N72 --ks 320 --series $SER --dbar 1e-8 --procs 2 --tag c5_n72 > $O/c5_n72.log 2>&1
rec c5_n72 $?
exit
}
