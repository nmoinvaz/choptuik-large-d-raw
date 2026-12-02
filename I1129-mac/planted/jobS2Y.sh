#!/bin/bash
{
cd /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/raw1129/I1129-mac/planted
export PYTHONPATH=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/site1129b
timeout 7200 nice -n 10 /Users/nathan/venv-314/bin/python planted_s2.py z0eval start/D1000_zJ0.5.npz s2/z0_hpeq_D1000.json --L=800 > s2/z0eval_hpeq_D1000.log 2>&1
echo "z0eval_hpeq_D1000 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_s2.txt
exit
}
