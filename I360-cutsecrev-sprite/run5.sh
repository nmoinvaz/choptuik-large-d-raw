cd ~/w360cutsecrev/solver/inner_conv
F=~/out360cutsecrev/fresh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for M in 5 7 11 13; do
  for c in "y0" "original" "deriv --count 3" "columns"; do
    echo "== M $M $c"; ( ulimit -v 5800000; nice -n 10 ~/venv/bin/python cut_second_review_check.py $c --centre $F/centre_M$M.json ); echo "exit $?"
  done
done
