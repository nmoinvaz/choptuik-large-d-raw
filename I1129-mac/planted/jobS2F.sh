#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P
export PYTHONPATH=$S/site1129b
for i in $(seq 1 360); do
  if grep -q 'jaccheck_D1000 rc' runs_s2.txt; then break; fi
  sleep 30
done
A="start/D1000_zJ0.5.npz s2/K_D1000.npz s2/z0_hpeq_D1000.json --L=800 --h0=1e-21 --sdir=s2/h21 --tmp=$S/s2tmp/h21"
timeout 10800 nice -n 10 /Users/nathan/venv-314/bin/python planted_s2.py chord $A --ctl=c1 > s2/h21/chord_c1.log 2>&1
echo "h21_c1 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_s2.txt
exit
}
