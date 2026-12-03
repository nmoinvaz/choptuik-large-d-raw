#!/bin/bash
# #1107 amendment 12, rerun with W scaled at x_m2 (code 5b25f4fb on): the column test, C5 at both starts, C5's
# control, C4 and its control at n = -55.9, then (if every check passes and every control fails) the march from C5's
# root with C4 at n = -72.3 beside it. At most 4 processes. Exit codes go to checks.txt.
{
cd /home/nathan/Source/choptuik-1107-qd/hp/i1107 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610/step3
O=$S/qd
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=$O/real_D16x.json
N56=$S/fix320/pts/fix3_0001_z0.npz
N72=$S/neg16j11/pts/fix1_0004_z0.npz
X="nice -n 10 $PY negn_qd.py"
git log --oneline -1 > $O/code3.txt
rec() { echo "$1 exit $2 $(date -u '+%Y-%m-%d %H:%M')" >> $O/checks.txt; }
$X cols --state $N72 > $O/cols/cols_n72_new.txt 2> $O/cols/cols_n72_new.err & p1=$!
$X cols --state $N56 > $O/cols/cols_n56_new.txt 2> $O/cols/cols_n56_new.err & p2=$!
wait $p1; rec cols_n72_new $?
wait $p2; rec cols_n56_new $?
$X solve $O/c5 --state $N56 --ks 320 --series $SER --dbar 1e-8 --procs 2 --tag c5_n56 > $O/c5_n56.log 2>&1 & p1=$!
$X solve $O/c5b --state $N72 --ks 320 --series $SER --dbar 1e-8 --procs 2 --tag c5_n72 > $O/c5_n72.log 2>&1 & p2=$!
wait $p1; c5=$?; rec c5_n56 $c5
wait $p2; c5b=$?; rec c5_n72 $c5b
R56=$O/c5/pts/c5_n56_0000_z0.npz
R72=$O/c5b/pts/c5_n72_0000_z0.npz
$X solve $O/c5 --state $R56 --ks 320 --series $SER --dbar 1e-8 --judge_only --mutate series --tag c5ctl_n56 \
  > $O/c5ctl_n56.log 2>&1; c5c=$?; rec c5ctl_n56 $c5c
$X lift $O/c4 --state $R56 --ks 320 --procs 2 --tag c4_n56 > $O/c4_n56.log 2>&1 & p1=$!
$X lift $O/c4 --state $R56 --ks 320 --procs 2 --mutate ddcentre --tag c4ctl_n56 > $O/c4ctl_n56.log 2>&1 & p2=$!
wait $p1; c4=$?; rec c4_n56 $c4
wait $p2; c4c=$?; rec c4ctl_n56 $c4c
if [ $c5 = 0 ] && [ $c5c = 1 ] && [ $c4 = 0 ] && [ $c4c = 1 ]; then
  rec gate 0
  if [ -f $R72 ]; then
    $X lift $O/c4 --state $R72 --ks 320 --procs 2 --tag c4_n72 > $O/c4_n72.log 2>&1 & p2=$!
  fi
  $X setup $O/march --state $R56 --ks 320 > $O/march.log 2>&1 || exit 1
  $X march $O/march --src start --ks 320 --series $SER --e_stop -0.065 --de 2.5e-4 --pdeg 3 --turn --procs 2 \
    --tag march >> $O/march.log 2>&1; rec march $?
  [ -n "$p2" ] && { wait $p2; rec c4_n72 $?; }
else
  rec gate 1
fi
exit
}
