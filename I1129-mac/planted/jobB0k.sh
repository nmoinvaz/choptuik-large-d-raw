#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
nice -n 15 /Users/nathan/venv-314/bin/python basin.py b0 start/D1000_zJ0.5.npz s2/K_D1000.npz s2/h21/main_it0.npz s2/h21/main.jsonl --it=0 --bmut=kcol > basin/b0_D1000_it0_kcol.log 2>&1
echo "b0_D1000_it0_kcol rc $? $(date -u '+%Y-%m-%d %H:%M') (rc 0 means the control fired)" >> runs_b.txt
exit 0
}
