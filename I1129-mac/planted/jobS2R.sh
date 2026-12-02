#!/bin/bash
{
cd /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
for r in 4 8; do
  HP_SLAVE_REFINE_OD=$r timeout 1800 nice -n 10 /Users/nathan/venv-314/bin/python hprefine.py start/D1000_zJ0.5.npz s2/s2prec_D1000_dps127_dmathp.json s2/hprefine_D1000_r$r.json > s2/hprefine_D1000_r$r.log 2>&1
  echo "hprefine_D1000_r$r rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_s2.txt
done
exit
}
