#!/bin/bash
{
cd /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
timeout 7200 nice -n 15 /Users/nathan/venv-314/bin/python band2.py v2 fam_D250_a2_b641.npz /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/states/D250.npz --B=1024 --json=band2/v2_D250.json > band2/v2_D250.log 2>&1
echo "v2_D250 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_band2.txt
exit
}
