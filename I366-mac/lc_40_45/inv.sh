#!/bin/zsh
# Rerun stored B8 records and compare them with the stored ones, dropping only the time fields. One run at a time.
# Usage, from the main repository's solver/proof: inv.sh <tag> <set>...   (writes inv_<tag>/ beside this script)
#   scan: b8m_scan.py arc 14, arc 73.89..16, full 73.89 against ../arc_review/ (as ../followups/invariance.sh)
#   lc:   b8m_lc.py --lip full 73.89 against b8m_lc_K4.log, b8m_lc_lip.json; arc 50 against ../followups/F3_lc_arc_L50*
#   h8:   b8m_h8.py arc, d0 = 1e7, at 40, 45, 50 against ../lc_chain/h8_L0_d0.out
#   lcj:  b8m_lcj.py on b8m_lc_K4.log against b8m_lcj.log and b8m_lcj.json
set -u
PY=${PY:-/Users/nathan/venv-314/bin/python}
HERE=${0:A:h}
RAW=${HERE:h}
TAG=${1:?tag}; shift
OUT=$HERE/inv_$TAG
if [[ -e $OUT ]]; then echo "exists: $OUT"; exit 2; fi
mkdir -p $OUT
ARC=(--outer=arc --rA=2e-6 --rW=2e-6)
{ git rev-parse HEAD; git status --short -- . ; } > $OUT/code.txt
same() {  # same <name> <ref> <new> [jq filter]
  local f=${4:-.}
  if [[ ! -s $3 ]]; then echo "MISSING $1"; rc=1; return; fi
  if cmp -s <(jq -cS "$f" $2) <(jq -cS "$f" $3); then echo "IDENTICAL $1"; else echo "DIFFERENT $1"; diff <(jq -cS "$f" $2) <(jq -cS "$f" $3) | head -6; rc=1; fi
}
rc=0
for set in "$@"; do
  case $set in
    scan)
      nice -n 10 $PY b8m_scan.py 4 14 $ARC --log=$OUT/L14.jsonl > $OUT/L14.out 2>&1
      nice -n 10 $PY b8m_scan.py 4 73.89,60,50,40,30,20,16 $ARC --log=$OUT/rows.jsonl > $OUT/rows.out 2>&1
      nice -n 10 $PY b8m_scan.py 4 73.89 --rA=2e-6 --rW=2e-6 --log=$OUT/full_L73.89.jsonl > $OUT/full_L73.89.out 2>&1
      same scan_L14 $RAW/arc_review/base_L14.jsonl $OUT/L14.jsonl 'del(.time)' >> $OUT/compare.txt
      same scan_rows $RAW/arc_review/base_rows.jsonl $OUT/rows.jsonl 'del(.time)' >> $OUT/compare.txt
      same scan_full_L73.89 $RAW/arc_review/unmut_full_L73.89.jsonl $OUT/full_L73.89.jsonl 'del(.time)' >> $OUT/compare.txt ;;
    lc)
      nice -n 10 $PY b8m_lc.py 4 73.89 --rA=2e-6 --rW=2e-6 --lip --log=$OUT/lc_full_L73.89.log \
        --lipout=$OUT/lc_full_L73.89_lip.json > $OUT/lc_full_L73.89.out 2>&1
      nice -n 10 $PY b8m_lc.py 4 50 $ARC --lip --log=$OUT/lc_arc_L50.log --lipout=$OUT/lc_arc_L50_lip.json \
        > $OUT/lc_arc_L50.out 2>&1
      same lc_full_L73.89 b8m_lc_K4.log $OUT/lc_full_L73.89.log 'del(.time, .lip.time)' >> $OUT/compare.txt
      same lc_full_lip b8m_lc_lip.json $OUT/lc_full_L73.89_lip.json >> $OUT/compare.txt
      same lc_arc_L50 $RAW/followups/F3_lc_arc_L50.log $OUT/lc_arc_L50.log 'del(.time, .lip.time)' >> $OUT/compare.txt
      same lc_arc_L50_lip $RAW/followups/F3_lc_arc_L50_lip.json $OUT/lc_arc_L50_lip.json >> $OUT/compare.txt ;;
    h8)
      for L in 40 45 50; do
        nice -n 10 $PY b8m_h8.py 4 $L --log=$RAW/lc_chain/arc${L}_d0.jsonl $ARC --d0=1e7 > $OUT/h8_${L}_d0.out 2> $OUT/h8_${L}_d0.err
        echo "exit $?" > $OUT/h8_${L}_d0.exit
        if cmp -s $RAW/lc_chain/h8_${L}_d0.out $OUT/h8_${L}_d0.out; then echo "IDENTICAL h8_$L"; else echo "DIFFERENT h8_$L"; rc=1; fi >> $OUT/compare.txt
      done ;;
    lcj)
      nice -n 10 $PY b8m_lcj.py --log=b8m_lc_K4.log --json=$OUT/lcj.json > $OUT/lcj.out 2>&1
      echo "exit $?" >> $OUT/lcj.out
      if cmp -s b8m_lcj.log $OUT/lcj.out; then echo "IDENTICAL lcj.out"; else echo "DIFFERENT lcj.out"; rc=1; fi >> $OUT/compare.txt
      same lcj_json b8m_lcj.json $OUT/lcj.json >> $OUT/compare.txt ;;
  esac
done
grep -q DIFFERENT $OUT/compare.txt && rc=1
cat $OUT/compare.txt
exit $rc
