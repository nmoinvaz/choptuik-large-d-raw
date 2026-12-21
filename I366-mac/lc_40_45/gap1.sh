#!/bin/zsh
# Gap 1 (b8m_lcj.py and b8m_lc_numcheck.py read the record's outer): invariance reruns and controls, one at a time.
# Usage, from the main repository's solver/proof: gap1.sh   (writes gap1/ beside this script)
set -u
PY=${PY:-/Users/nathan/venv-314/bin/python}
HERE=${0:A:h}
OUT=$HERE/gap1
LCC=$HERE/../lc_chain
OLD=${OLD:-}
run() { local name=$1; shift; nice -n 10 $PY "$@" > $OUT/$name.out 2>&1; echo "exit $?" >> $OUT/$name.out; echo "$name: $(tail -1 $OUT/$name.out)"; }
{ git rev-parse HEAD; git status --short -- . ; } > $OUT/code.txt
run lcj b8m_lcj.py --log=b8m_lc_K4.log --json=$OUT/lcj.json
run lcj_mut_kernel b8m_lcj.py --log=b8m_lc_K4.log --mutate=kernel
run lcj_mut_Om b8m_lcj.py --log=b8m_lc_K4.log --mutate=Om
run lcj_mut_ustar b8m_lcj.py --log=b8m_lc_K4.log --mutate=ustar
run lcj_arc_L50 b8m_lcj.py --log=$LCC/lc50.log --L0=50 --outer=arc
run numcheck_n1e3 b8m_lc_numcheck.py 1000 --log=b8m_lc_K4.log
run lc_arc_L73.89 b8m_lc.py 4 73.89 --outer=arc --rA=2e-6 --rW=2e-6 --log=$OUT/lc_arc_L73.89.log
cat b8m_lc_K4.log $OUT/lc_arc_L73.89.log > $OUT/mixed_L73.89.log
run lcj_mixed b8m_lcj.py --log=$OUT/mixed_L73.89.log --json=$OUT/lcj_mixed.json
run lcj_mixed_mut_outer b8m_lcj.py --log=$OUT/mixed_L73.89.log --mutate=outer
run numcheck_mixed b8m_lc_numcheck.py 1000 --log=$OUT/mixed_L73.89.log
run numcheck_mixed_mut_outer b8m_lc_numcheck.py 1000 --log=$OUT/mixed_L73.89.log --mutate=outer
run numcheck_mixed_arc b8m_lc_numcheck.py 1000 --log=$OUT/mixed_L73.89.log --outer=arc
run numcheck_arc_L45 b8m_lc_numcheck.py 1000 --log=$LCC/lc45.log --L0=45 --outer=arc
if [[ -n $OLD ]]; then
  PYTHONPATH=$PWD run old_lcj_mixed $OLD/b8m_lcj.py --log=$OUT/mixed_L73.89.log
  PYTHONPATH=$PWD run old_numcheck_mixed $OLD/b8m_lc_numcheck.py 1000 --log=$OUT/mixed_L73.89.log
fi
{
  for p in lcj:b8m_lcj.log lcj_mixed:b8m_lcj.log numcheck_n1e3:b8m_lc_numcheck_n1e3.log numcheck_mixed:b8m_lc_numcheck_n1e3.log; do
    if cmp -s ${p##*:} $OUT/${p%%:*}.out; then echo "IDENTICAL ${p%%:*}.out = ${p##*:}"; else echo "DIFFERENT ${p%%:*}.out ${p##*:}"; diff ${p##*:} $OUT/${p%%:*}.out | head; fi
  done
  for p in lcj lcj_mixed; do
    if cmp -s <(jq -S . b8m_lcj.json) <(jq -S . $OUT/$p.json); then echo "IDENTICAL $p.json = b8m_lcj.json"; else echo "DIFFERENT $p.json"; fi
  done
  for p in lcj_mut_kernel:kernel lcj_mut_Om:Om; do
    grep -F "MUTATION ${p##*:}" b8m_lcj_mutations.log | cmp -s - <(grep -F "MUTATION" $OUT/${p%%:*}.out) && echo "IDENTICAL verdict ${p%%:*}" || echo "DIFFERENT verdict ${p%%:*}"
  done
} > $OUT/compare.txt
cat $OUT/compare.txt
