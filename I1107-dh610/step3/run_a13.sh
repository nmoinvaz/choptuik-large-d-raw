#!/bin/bash
# #1107 amendment 13 (worktree choptuik-1107-qd2): A, C5 restarted at n = -72.3 from the stalled state with the c0
# block's Jacobian step 1e-11; B, the homotopy in x_m2 from fix1_0004 with the same Jacobian. 2 + 2 processes.
{
cd /home/nathan/Source/choptuik-1107-qd2/hp/i1107 || exit 1
S=/home/nathan/Source/raw-i1107/I1107-dh610/step3
O=$S/qd
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
SER=$O/real_D16x.json
X="nice -n 10 $PY negn_qd.py"
git log --oneline -1 > $O/code13.txt
rec() { echo "$1 exit $2 $(date -u '+%Y-%m-%d %H:%M')" >> $O/checks.txt; }
$X solve $O/c5r --state $O/c5b/pts/c5_n72_0000_z0.npz --ks 320 --series $SER --dbar 1e-8 --procs 2 --jstep_c0 1e-11 \
  --save_jac --tag c5r_n72 > $O/c5r_n72.log 2>&1 & p1=$!
$X homotopy $O/hom72 --state $S/neg16j11/pts/fix1_0004_z0.npz --ks 320 --series $SER --procs 2 --jstep_c0 1e-11 \
  --tag hom72 > $O/hom72.log 2>&1 & p2=$!
wait $p1; rec c5r_n72 $?
wait $p2; rec hom72 $?
exit
}
