#!/bin/bash
# item 2: regenerate lemma6a_M3_cert at main (wip/i1158-b7), then its two controls
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-i800/bin/python
S=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad/item2
cd $HOME/Source/choptuik-1158b7/solver/proof || exit 9
date -u '+start %F %H:%M' > $S/item2.out
git rev-parse --short HEAD >> $S/item2.out
t0=$(date +%s)
nice -n 10 $PY lemma6_jump_M.py --M=3 --box=data/A_M_6a_M3_1e-10_in.json --save-B=lemmas_M_runs/lemma6a_M3_cert_B.json \
  --json=lemmas_M_runs/lemma6a_M3_cert.json > lemmas_M_runs/lemma6a_M3_cert.log 2>&1
rc=$?
echo "exit $rc" >> lemmas_M_runs/lemma6a_M3_cert.log
echo "main rc=$rc seconds=$(( $(date +%s)-t0 ))" >> $S/item2.out
for m in partial coords; do
  t1=$(date +%s)
  nice -n 10 $PY lemma6_jump_M.py --M=3 --box=data/A_M_6a_M3_1e-10_in.json --load-B=lemmas_M_runs/lemma6a_M3_cert_B.json --mutate=$m > $S/ctl_$m.log 2>&1
  echo "exit $?" >> $S/ctl_$m.log
  echo "ctl $m rc=$(tail -1 $S/ctl_$m.log) seconds=$(( $(date +%s)-t1 ))" >> $S/item2.out
done
date -u '+done %F %H:%M' >> $S/item2.out
