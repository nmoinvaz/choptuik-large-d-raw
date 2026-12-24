cd ~/w361cs
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for m in r1 eps h; do
  nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py selftest --mutate=$m > ~/out361cs/mut_$m.log 2>&1
  echo "mutate $m exit $?" >> ~/out361cs/mut_summary.log
done
