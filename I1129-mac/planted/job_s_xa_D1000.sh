#!/bin/bash
{
cd /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
timeout 3600 nice -n 10 /Users/nathan/venv-314/bin/python band2s.py xa fam_D1000_a2_b1302.npz /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/states/D1000.npz --B=1024 --json=band2/s_xa_D1000.json > band2/s_xa_D1000.log 2>&1
echo "s_xa_D1000 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_band2.txt
exit
}
