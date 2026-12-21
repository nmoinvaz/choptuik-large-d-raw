#!/bin/zsh
# Rerun the stored B8 rows and compare them with I366-mac/arc_review/, dropping only the time field.
# Usage, from the main repository's solver/proof: invariance.sh <tag>   (writes inv_<tag>/ beside this script)
set -u
PY=${PY:-/Users/nathan/venv-314/bin/python}
HERE=${0:A:h}
RAW=${HERE:h:h}
TAG=${1:?tag}
OUT=$HERE/inv_$TAG
if [[ -e $OUT ]]; then echo "exists: $OUT"; exit 2; fi
mkdir -p $OUT
ARC=(--outer=arc --rA=2e-6 --rW=2e-6)
{ git -C $PWD rev-parse HEAD; git -C $PWD status --short -- . ; } > $OUT/code.txt
nice -n 10 $PY b8m_scan.py 4 14 $ARC --log=$OUT/L14.jsonl > $OUT/L14.out 2>&1 &
{ nice -n 10 $PY b8m_scan.py 4 73.89,60,50,40,30,20,16 $ARC --log=$OUT/rows.jsonl > $OUT/rows.out 2>&1
  nice -n 10 $PY b8m_scan.py 4 73.89 --rA=2e-6 --rW=2e-6 --log=$OUT/full_L73.89.jsonl > $OUT/full_L73.89.out 2>&1; } &
wait
rc=0
for pair in L14:base_L14 rows:base_rows full_L73.89:unmut_full_L73.89; do
  new=$OUT/${pair%%:*}.jsonl
  ref=$RAW/I366-mac/arc_review/${pair##*:}.jsonl
  if [[ ! -s $new ]]; then echo "MISSING $new"; rc=1; continue; fi
  if cmp -s <(jq -cS 'del(.time)' $ref) <(jq -cS 'del(.time)' $new); then
    echo "IDENTICAL ${pair%%:*} ($(wc -l < $new | tr -d ' ') records)"
  else
    echo "DIFFERENT ${pair%%:*}"; diff <(jq -cS 'del(.time)' $ref) <(jq -cS 'del(.time)' $new) | head -20; rc=1
  fi
done > $OUT/compare.txt
cat $OUT/compare.txt
exit $rc
