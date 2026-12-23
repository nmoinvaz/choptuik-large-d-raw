#!/bin/bash
# #1326: the held solve from a seed, the ks gate, and harmonics 5-13 released (the recipe of #1098's ladder_point2.sh to
# rls13), in OUT/<which>_D<D>/. WHICH known: the verdict compares Delta after harmonic 13 with REF (bar 1e-20).
#     second.sh WHICH D KC THREADS CAP_HOURS LO HI [REF]        LO, HI: the range Delta must end in
{
W=$1; D=$2; KC=$3; T=$4; CAP=$5; LO=$6; HI=$7; REF=${8:-}
HERE=$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)
O=$HERE/${W}_D$D
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
C=$(git rev-parse --short=8 HEAD); G=$HERE/seeds/g${D}_$W.npz
KS=$($PY -c "import math; print(math.ceil(1.5 * ($D - 2)) + 20)"); A=$($PY -c "print(max(8.0, ($D - 2) / 400.0))")
KS0=$($PY -c "print(int(round(1.2 * ($D - 2), -1)))"); DF=$D.0000
[ -s "$G" ] && [ ! -e "$O/run.log" ] || { echo "no seed, or $O has a run"; exit 1; }
mkdir -p $O/jump $O/rls $O/rls13
END=$(( $(date +%s) + CAP * 3600 ))
left() { echo $(( END - $(date +%s) )); }
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
stop() { say "STOP: $1"; echo "VERDICT $W D $D: STOP, $1" >> $O/run.log; exit 2; }
say "start $W D $D ks $KS kc $KC a $A threads $T cap $CAP h commit $C"
timeout $(left) $PY -u form_s.py jump $O/jump --D $D --states_s $G --deg 0 --held 1 --mob $A --ks $KS --kc $KC --delta fit \
  --tol 1e-300 --it_max 12 --threads $T --commit $C > $O/jump/jump.log 2>&1
say "held solve rc $?"
[ -z "${HELD_ONLY:-}" ] || { say "held only: $(grep -E '^  (NOT )?converged' $O/jump/jump.log | cut -c1-90)"; exit; }
J=$O/jump/jump_s_D$DF.npz
grep -q "^  converged" $O/jump/jump.log && [ -s $J ] || stop "the held solve did not converge"
$PY -u ks_gate.py $J --bar 1e-64 --threads $T --down 1 --step 100 --ks0 $KS0 > $O/jump/ks_gate.log 2>&1
KSG=$(grep -oE "^gate ks [0-9]+" $O/jump/ks_gate.log | awk '{print $3}')
say "ks gate ${KSG:-none}"
[ -n "$KSG" ] || stop "no ks passes the gate"
if [ "$KSG" != "$KS" ]; then
  $PY $HERE/variant_state.py $HP $J $O/jump/jump_ks$KSG.npz ks=$KSG >> $O/run.log 2>&1 || stop "the gated state"
  J=$O/jump/jump_ks$KSG.npz
fi
R=$J
for h in 5 7 9 11; do
  timeout $(left) $PY -u form_s.py release_ls $R $O/rls --harm $h --kmax 13 --jac qd --jac_by 9:qq,11:qq,13:qq --res od --tol 1e-36 --tol_h 1e-30 \
    --ddelta 1 --threads $T --outer 8 --inner_chord 0 --commit $C >> $O/rls/rls.log 2>&1
  say "h$h rc $?"
  R=$O/rls/release_ls_h${h}_D$DF.npz
  [ -s $R ] || stop "harmonic $h is not released"
done
timeout $(left) $PY -u form_s.py release_ls $R $O/rls13 --harm 13 --kmax 13 --jac qd --jac_by 13:qq --res od --tol 1e-48 --tol_h 1e-44 \
  --ddelta 1e-25 --threads $T --outer 8 --inner_chord 0 --commit $C > $O/rls13/rls.log 2>&1
say "h13 rc $?"
R=$O/rls13/release_ls_h13_D$DF.npz
[ -s $R ] || stop "harmonic 13 is not released"
$PY $HERE/verdict.py $HP $W $D $R $J $LO $HI $REF >> $O/run.log 2>&1
say "end"
exit
}
