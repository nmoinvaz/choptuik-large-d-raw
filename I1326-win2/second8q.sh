#!/bin/bash
# #1326: the second solution at D 8000 from the solved states' own polynomial in 1/n (second_walk.py --plain=1 --deg=7,
# D 519 to 220), harmonics 3-13 released in turn after a settle step. The first try (second_D8000) started 4e-5 off.
#     second8q.sh THREADS CAP_HOURS
{
T=$1; CAP=$2; D=8000; W=second
HERE=D:/choptuik-large-d-raw/I1326-win2; O=$HERE/second8q_D$D
HP=C:/Users/nathan/Source/choptuik-second8/hp; PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
[ ! -e $O ] || { echo "$O exists"; exit 1; }
mkdir -p $O/rls $O/rls13; cd $HP || exit 1; C=$(git rev-parse --short=8 HEAD)
END=$(( $(date +%s) + CAP * 3600 ))
left() { echo $(( END - $(date +%s) )); }
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
stop() { say "STOP: $1"; echo "VERDICT $W D $D: STOP, $1" >> $O/run.log; exit 2; }
cp $HERE/seeds/forecast8p.txt $O/forecast.txt || exit 1
say "start second8q D $D threads $T cap $CAP h commit $C"
$PY $HERE/graft.py $HP $HERE/seeds/p7_D8000.npz $HERE/second_D8000/jump/jump_s_D8000.0000.npz $O/start.npz $T >> $O/run.log 2>&1 || stop "no start"
R=$O/start.npz; ST="--settle 1"
for h in 3 5 7 9 11; do
  timeout $(left) $PY -u form_s.py release_ls $R $O/rls --harm $h --kmax 13 --it_in 8 --jac qd --res od --tol 1e-36 --tol_h 1e-30 \
    --ddelta 1 --threads $T --outer 8 --inner_chord 0 --commit $C $ST >> $O/rls/rls.log 2>&1
  say "h$h rc $? | $(grep -E 'settled at|outer 0: target|released' $O/rls/rls.log | tail -1 | sed 's/^ *//' | cut -c1-150)"
  R=$O/rls/release_ls_h${h}_D$D.0000.npz; ST=
  [ -s $R ] || stop "harmonic $h is not released"
done
timeout $(left) $PY -u form_s.py release_ls $R $O/rls13 --harm 13 --kmax 13 --jac qd --res od --tol 1e-48 --tol_h 1e-44 \
  --ddelta 1e-25 --threads $T --outer 8 --inner_chord 0 --commit $C > $O/rls13/rls.log 2>&1
say "h13 rc $?"
R=$O/rls13/release_ls_h13_D$D.0000.npz
[ -s $R ] || stop "harmonic 13 is not released"
$PY $HERE/verdict.py $HP $W $D $R $O/start.npz 1.4978 1.4983 >> $O/run.log 2>&1
say "end"
exit
}
