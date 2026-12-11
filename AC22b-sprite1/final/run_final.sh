#!/bin/sh
# Final controls of the real-data series (run from solver/harmony/brownian with ~/venv active).
C=$HOME/outac22b/cc; O=$HOME/outac22b/final
cd $HOME/wac22b/solver/harmony/brownian
echo "\$ series_center.py 60 1e-45 $HOME/outac22b/an/c050_c100 --circle=c050(+b) --circle=c100" > $O/series_center.log
python series_center.py 60 1e-45 $HOME/outac22b/an/c050_c100 --circle=$C/c050_r040.jsonl+$C/c050_r040_b.jsonl --circle=$C/c100_r080.jsonl >> $O/series_center.log 2>&1; echo "exit $?" >> $O/series_center.log
echo "\$ series_center.py ... --mutate=sample" > $O/series_center_mutate.log
python series_center.py 60 1e-45 $HOME/outac22b/an/c050_c100_mut --circle=$C/c050_r040.jsonl+$C/c050_r040_b.jsonl --circle=$C/c100_r080.jsonl --mutate=sample >> $O/series_center_mutate.log 2>&1; echo "exit $?" >> $O/series_center_mutate.log
