#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P
export PYTHONPATH=$S/site1129b
A="start/D1000_zJ0.5.npz s2/K_D1000.npz s2/z0_hpeq_D1000.json --L=800 --h0=1e-21 --sdir=s2/h21 --tmp=$S/s2tmp/h21"
for c in c2 c2f; do
  timeout 3600 nice -n 10 /Users/nathan/venv-314/bin/python planted_s2.py chord $A --ctl=$c > s2/h21/chord_$c.log 2>&1
  echo "h21_$c rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_s2.txt
done
timeout 14400 nice -n 10 /Users/nathan/venv-314/bin/python planted_s2.py chord $A --ctl=main > s2/h21/chord_main.log 2>&1
echo "h21_main rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_s2.txt
exit
}
