#!/bin/zsh
cd ~/w364w/solver/proof
for L in 82 89 100 70; do
  nice -n 10 ~/venv/bin/python j1_h2_second.py chain --lnn=$L --pad=1e-12 --out=/home/sprite/out364w/final_chain_${L}_1e-12.json > ~/out364w/final_chain_$L.log 2>&1
  echo "chain $L exit $?" >> ~/out364w/final_chain_summary.txt
done
