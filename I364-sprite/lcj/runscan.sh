#!/bin/bash
# usage: runscan.sh LN ZB  (closure only, M = 3, box uniq, full mode, fixed Z_B)
cd ~/out364n/lc
nohup nice -n 10 ~/venv/bin/python ~/w364n/solver/proof/b8m3_lc.py scan $1 --M=3 --box=uniq --outer=full --zb=$2 --out=scan_$1_$2.jsonl > scan_$1_$2.log 2>&1 &
