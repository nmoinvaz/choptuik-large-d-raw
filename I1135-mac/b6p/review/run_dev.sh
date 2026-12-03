#!/bin/bash
# Dev review runs of row 15 against `import DSS.LemmaB6PSolve`: two Lean processes at a time, then per-break checks.
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
export LEAN_NUM_THREADS=2
PY=/Users/nathan/venv-314/bin/python
R=scratch1135/b6p/review
date -u '+%Y-%m-%d %H:%M start'
run() {
  t0=$(date +%s)
  nice -n 10 timeout 1800 lake env lean $R/dev_$1.lean > $R/dev_$1.log 2>&1
  e=$?
  echo "$1 exit $e $(( $(date +%s) - t0 )) s errors $(grep -c ': error' $R/dev_$1.log) $(date -u '+%H:%M')"
}
run MustFail1135ba & run MustFail1135bb & wait
run MustFail1135bc & run MustFail1135bd & wait
run Axioms1135ba
for s in ba bb bc bd; do
  $PY $R/perbreak_zv.py $s $R/dev_MustFail1135$s.log $R/dev_MustFail1135$s.lean > $R/dev_perbreak_$s.log 2>&1
  echo "perbreak_$s exit $?"; cat $R/dev_perbreak_$s.log
done
$PY $R/axcheck.py $R/dev_Axioms1135ba.lean $R/dev_Axioms1135ba.log > $R/dev_axcheck.log 2>&1
echo "axcheck exit $?"; tail -3 $R/dev_axcheck.log
date -u '+%Y-%m-%d %H:%M done'
exit
}
