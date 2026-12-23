#!/bin/bash
# #1326: harmonic 13 released from the state after harmonic 11, and the verdict: second_own.sh's last two steps with --it_in N
# (the inner solves' step cap; the default 6 ends them short on the third solution). env HP, PY
#     h13_own.sh WHICH D THREADS CAP_HOURS IT_IN LO HI [REF]
{
W=$1; D=$2; T=$3; CAP=$4; IT=$5; LO=$6; HI=$7; REF=${8:-}
HERE=$(cd "$(dirname "$0")" && pwd); O=$HERE/${W}_D$D; DF=$D.0000
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
C=$(git rev-parse --short=8 HEAD); [ ! -e $O/rls13 ] || { echo "$O/rls13 exists"; exit 1; }
mkdir -p $O/rls13
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
say "h13 again with --it_in $IT threads $T commit $C"
timeout $(( CAP * 3600 )) $PY -u form_s.py release_ls $O/rls/release_ls_h11_D$DF.npz $O/rls13 --harm 13 --kmax 13 --jac qd --res od \
  --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --it_in $IT --threads $T --outer 8 --inner_chord 0 --own 1 --commit $C > $O/rls13/rls.log 2>&1
say "h13 rc $?"
R=$O/rls13/release_ls_h13_D$DF.npz
grep -qE "^  h13 outer .*: released" $O/rls13/rls.log && [ -s $R ] || { say "STOP: harmonic 13 is not released"; echo "VERDICT $W D $D: STOP" >> $O/run.log; exit 2; }
$PY $HERE/verdict.py $HP $W $D $R $O/jump/jump_s_D$DF.npz $LO $HI $REF >> $O/run.log 2>&1
say "end"
exit
}
