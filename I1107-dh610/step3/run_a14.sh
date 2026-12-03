#!/bin/bash
# #1107 amendment 14 (worktree choptuik-1107-qd2): C5 with second-order corrections (--soc 4, --tau 1e-18, c0 step
# 1e-11) from the stalled n = -72.3 state and from fix3_0001 (n = -55.9), 2 + 2 processes
{
cd /home/nathan/Source/choptuik-1107-qd2/hp/i1107 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610/step3
O=$S/qd
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=$O/real_D16x.json
X="nice -n 10 $PY negn_qd.py"
G="--ks 320 --series $SER --dbar 1e-8 --procs 2 --jstep_c0 1e-11 --tau 1e-18 --soc 4 --save_jac"
git log --oneline -1 > $O/code14.txt
rec() { echo "$1 exit $2 $(date -u '+%Y-%m-%d %H:%M')" >> $O/checks.txt; }
$X solve $O/c5s --state $O/c5b/pts/c5_n72_0000_z0.npz $G --tag c5s_n72 > $O/c5s_n72.log 2>&1 & p1=$!
$X solve $O/c5s --state $S/fix320/pts/fix3_0001_z0.npz $G --tag c5s_n56 > $O/c5s_n56.log 2>&1 & p2=$!
wait $p1; rec c5s_n72 $?
wait $p2; rec c5s_n56 $?
exit
}
