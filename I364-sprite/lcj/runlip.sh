#!/bin/bash
# usage: runlip.sh LN ZB  (closure, Lipschitz matrix and contraction; M = 3, box uniq, full mode, fixed Z_B)
cd ~/out364n/lc
nohup nice -n 10 ~/venv/bin/python ~/w364n/solver/proof/b8m3_lc.py lip $1 --M=3 --box=uniq --outer=full --zb=$2 --lipout=lip_$1_$2.json --out=lip_$1_$2.jsonl > lip_$1_$2.log 2>&1 &
