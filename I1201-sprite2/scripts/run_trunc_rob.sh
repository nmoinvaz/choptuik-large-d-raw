#!/bin/bash
# Robustness of the truncation's P rate: planted window 0.05, 300 draws, at the cuts where P is near or below the bar.
source ~/venv/bin/activate
R=~/out1201b/R7; P=~/w1201b/solver/lowd_law/part2.py
printf '%s\n' 3.024 3.022 3.020 3.018 3.016 3.014 | xargs -P 4 -I{} bash -c 'LOWD_TABLE='"$R"'/tables/trunc_{}.csv nice -n 10 python -B '"$P"' planted --window 0.05 --errmodel C --nreal 300 --out '"$R"'/rob/planted_0.05_C_{}_n300.json > '"$R"'/rob/planted_0.05_C_{}_n300.log 2>&1; echo "{} exit $?" >> '"$R"'/rob/exit_codes.txt'
echo done > $R/rob/DONE
