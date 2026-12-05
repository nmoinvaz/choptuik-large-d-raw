#!/bin/zsh
# C2 sweep: the fix with one chain_fit row's key rounded again, one run per row (the 12 rows of keys_check.log)
cd ~/w1229/hp
for D in 239.02578125 240.1244140625 240.5058837890625 240.887353515625 241.36419067382812 241.96023712158203 242.7052951812744 243.6366177558899 244.6366177558899 245.1366177558899 245.6366177558899; do
  nice -n 10 ~/venv/bin/python track_c.py csv --mutate=round6:$D --out=$HOME/out1229/runs/sweep/delta_series_mut_$D.csv > ~/out1229/runs/sweep/log_$D.txt 2>&1
done
echo done > ~/out1229/runs/sweep/DONE
