#!/bin/bash
{
cd /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
timeout 5400 nice -n 10 /Users/nathan/venv-314/bin/python s2prec.py start/D1000_zJ0.5.npz s2/z0_D1000.json s2/s2prec_D1000_dps127_dmathp.json --dps=127 --dmat=hp > s2/s2prec_D1000_dps127_dmathp.log 2>&1
echo "s2prec_D1000_dps127_dmathp rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_s2.txt
exit
}
