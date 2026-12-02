#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P
export PYTHONPATH=$S/site1129b
timeout 3600 nice -n 15 /Users/nathan/venv-314/bin/python s0scan.py start/D1000_zJ0.5.npz $S/s2tmp/z0_ampl.npz,$S/s2tmp/z0_ampl_dps127_dmathp.npz s2/s0scan_D1000.json --ranges=2:20,20:60,60:200,200:498 > s2/s0scan_D1000.log 2>&1
rc=$?
echo "s0scan_D1000 rc $rc $(date -u '+%Y-%m-%d %H:%M')" >> runs_s2.txt
exit
}
