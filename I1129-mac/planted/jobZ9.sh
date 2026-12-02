#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
PY=/Users/nathan/venv-314/bin/python
for i in $(seq 1 6480); do pgrep -f jobZ1.sh > /dev/null || break; sleep 10; done
pgrep -f jobZ1.sh > /dev/null && { echo "jobZ9: jobZ1 still running after 18 h $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt; exit 1; }
echo "jobZ9 start (chord_h1e-17_f2: n 20 rerun under the two-cut rule, in jobZ1's lane) $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
timeout 10800 nice -n 10 $PY freeze.py chord start/D1000_zJ0.5.npz s2/K_D1000.npz --h0=1e-17 --tag=chord_h1e-17_f2 > freeze/chord_h1e-17_f2.log 2>&1
echo "chord_h1e-17_f2 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
exit 0
}
