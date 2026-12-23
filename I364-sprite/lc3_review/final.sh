#!/bin/zsh
cd ~/w364m/solver/proof
PY=~/venv/bin/python
O=~/out364m
run() { echo "\$ $*" ; "$@" ; echo "exit $?" ; echo ; }
{
run $PY lc3_review.py series
run $PY lc3_review.py check
run $PY lc3_review.py check --mutate=beta
run $PY lc3_review.py kernel --lnn=15
run $PY lc3_review.py kernel --lnn=20
run $PY lc3_review.py kernel --lnn=15 --mutate=nl
run $PY lc3_review.py box
run $PY lc3_review.py truth --lnn=15 --from=$O/truth_L15b.json --bands=b8m3_lc_scan_K4_arc_uniq.jsonl
run $PY lc3_review.py truth --lnn=15 --from=$O/truth_L15b.json --mutate=c5
run $PY lc3_review.py truth --lnn=15 --from=$O/truth_L15b.json --bands=b8m3_lc_scan_K4_arc_uniq.jsonl --mutate=hb
run $PY lc3_review.py dcheck --rec=b8m3_lc_scan_K4_arc_uniq.jsonl --L0=15
run $PY lc3_review.py dcheck --rec=b8m3_lc_scan_K4_arc_uniq.jsonl --L0=20
run $PY lc3_review.py dcheck --rec=b8m3_lc_scan_K4_arc_uniq.jsonl --L0=15 --mutate=r4
run $PY lc3_review.py dcheck --rec=b8m3_lc_scan_K4_arc_uniq.jsonl --L0=15 --mutate=hb
} > $O/final.log 2>&1
echo DONE >> $O/final.log
