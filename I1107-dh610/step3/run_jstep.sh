#!/bin/bash
# #1107: the Jacobian's columns at C5's stalled state at n = -72.3 with steps 1e-8, 1e-9, 1e-10 (negn_qd.py cols,
# worktree choptuik-1107-qd2), two at a time
{
cd /home/nathan/Source/choptuik-1107-qd2/hp/i1107 || exit 1
O=/home/nathan/Source/raw-i1107/I1107-dh610/step3/qd/cols
ST=/home/nathan/Source/raw-i1107/I1107-dh610/step3/qd/c5b/pts/c5_n72_0000_z0.npz
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
git log --oneline -1 > $O/code_jstep.txt
C=0,6,12,20,28,36,44,45,52,60
for h in 1e-8 1e-9; do
  nice -n 10 $PY negn_qd.py cols $O/jstep_n72_$h.npz --state $ST --cols $C --jstep $h > $O/jstep_n72_$h.txt 2>/dev/null &
done
wait
nice -n 10 $PY negn_qd.py cols $O/jstep_n72_1e-10.npz --state $ST --cols $C --jstep 1e-10 > $O/jstep_n72_1e-10.txt 2>/dev/null
exit
}
