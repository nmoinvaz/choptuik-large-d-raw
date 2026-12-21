#!/bin/zsh
# The scan: Lemma LC in arc mode at ln n0 = 40..44, then B8 in arc mode with d0 = 1e7 and (H8)(ii) at 41..44.
# One process at a time. Usage, from the main repository's solver/proof: scan.sh   (writes into this folder)
set -u
PY=${PY:-/Users/nathan/venv-314/bin/python}
OUT=${0:A:h}
ARC=(--outer=arc --rA=2e-6 --rW=2e-6)
{ git rev-parse HEAD; git status --short -- . ; } > $OUT/scan_code.txt
date -u '+start %Y-%m-%d %H:%M' > $OUT/scan_times.txt
for L in 40 41 42 43 44; do
  nice -n 10 $PY b8m_lc.py 4 $L $ARC --lip --lipout=$OUT/lc${L}_lip.json --log=$OUT/lc${L}.log > $OUT/lc${L}.out 2>&1
  echo "exit $?" >> $OUT/lc${L}.out
  date -u "+lc$L %H:%M" >> $OUT/scan_times.txt
done
for L in 41 42 43 44; do
  nice -n 10 $PY b8m_scan.py 4 $L $ARC --d0=1e7 --log=$OUT/arc${L}_d0.jsonl > $OUT/arc${L}_d0.out 2>&1
  echo "exit $?" >> $OUT/arc${L}_d0.out
  nice -n 10 $PY b8m_h8.py 4 $L --log=$OUT/arc${L}_d0.jsonl $ARC --d0=1e7 > $OUT/h8_${L}_d0.out 2> $OUT/h8_${L}_d0.err
  echo "exit $?" > $OUT/h8_${L}_d0.exit
  date -u "+arc_h8_$L %H:%M" >> $OUT/scan_times.txt
done
date -u '+end %Y-%m-%d %H:%M' >> $OUT/scan_times.txt
