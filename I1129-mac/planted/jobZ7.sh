#!/bin/bash
{
cd "$(dirname "$0")"
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
PY=/Users/nathan/venv-314/bin/python
echo "jobZ7 start (floor24 diagnostic of the n 24 floor, nice 15) $(date -u '+%Y-%m-%d %H:%M')" >> runs_z.txt
nice -n 15 $PY floor24.py start/D1000_zJ0.5.npz s2/K_D1000.npz basin/Kfull_D1000.npz > freeze/floor24.log 2>&1
echo "floor24 rc $? $(date -u '+%Y-%m-%d %H:%M') (rc 0: check passed and its control fired)" >> runs_z.txt
exit
}
