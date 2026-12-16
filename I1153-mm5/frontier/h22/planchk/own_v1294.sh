#!/bin/bash
# own_v1294.sh W... : the own-plan check of point_check.sh on venv-1294 (t5 m402), a measurement: no gate, no stop file. Logs <W>_pt_own_v1294.log/.time.
S=$HOME/Source; RAW=$S/raw-1274; H=$RAW/I1153-mm5/frontier/h22; Q=$H/planchk
WT=$S/choptuik-i1294; PY=$S/venv-1294/bin/python
for w in "$@"; do
  st=$(ls $H/$w/nh*_M320.npz | grep -v ckpt); tag=${w}_pt_own_v1294; log=$Q/$tag.log
  echo "$(date -u '+%F %T') cd $WT/hp && nice -n 10 $PY i1274/rii.py $Q/$tag.jsonl $st --sigma 7 --tilt --match out --plan own --check_only --threads 4" | tee -a $Q/commands3.txt
  echo "start $(date -u '+%F %T')" > $log
  ( cd $WT/hp && /usr/bin/time -l -o $Q/$tag.time nice -n 10 timeout 3600 $PY i1274/rii.py $Q/$tag.jsonl $st --sigma 7 --tilt --match out --plan own --check_only --threads 4 ) >> $log 2>&1
  rc=$?; echo "end $(date -u '+%F %T')" >> $log; echo "run rc $rc" >> $log
  echo "$(date -u '+%F %T') $tag rc $rc: $(grep -E 'plan own; ' $log | cut -c1-200)" | tee -a $Q/commands3.txt
done
