#!/bin/bash
{
cd /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
for c in c2 c2f c1; do
  timeout 10800 nice -n 10 /Users/nathan/venv-314/bin/python planted_s2.py chord start/D1000_zJ0.5.npz s2/K_D1000.npz s2/z0_hpeq_D1000.json --ctl=$c --L=800 > s2/chord_$c.log 2>&1
  echo "chord_$c rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_s2.txt
done
exit
}
