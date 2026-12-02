#!/bin/bash
{
cd /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
n=0
until grep -q '^kmat_D1000 rc' runs_s2.txt || [ $n -ge 180 ]; do sleep 60; n=$((n+1)); done
if grep -q '^kmat_D1000 rc 0' runs_s2.txt && grep -q '^z0eval_hpeq_D1000 rc 0' runs_s2.txt; then
  echo "chord gate open $(date -u '+%Y-%m-%d %H:%M')" >> runs_s2.txt
  nohup ./jobS2M.sh > /dev/null 2>&1 &
  nohup ./jobS2C.sh > /dev/null 2>&1 &
  wait
else
  echo "chord gate closed (kmat or z0eval not rc 0, or 3 h cap) $(date -u '+%Y-%m-%d %H:%M')" >> runs_s2.txt
fi
exit
}
