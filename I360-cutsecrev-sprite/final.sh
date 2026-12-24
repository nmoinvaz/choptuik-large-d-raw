cd ~/w360cutsecrev/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=~/out360cutsecrev
PY=~/venv/bin/python
run() { echo "== $*"; ( ulimit -v 5000000; nice -n 10 "$@" ) 2>&1 | tail -${TAILN:-3}; echo "exit ${PIPESTATUS[0]}"; }
mkdir -p $O/fresh2
for M in 1 3 5 9; do run $PY cut_second_review_check.py lemma --M $M --N 9 --trials 3; done
for mu in swap oneshot ximix cutlate vshift frho; do TAILN=1 run $PY cut_second_review_check.py lemma --M 9 --N 9 --trials 1 --mutate $mu; done
TAILN=2 run $PY nk_cut_second_compare.py
TAILN=1 run $PY nk_cut_second_compare.py --mutate shift
echo "== table 1..13 from no stored center"; date -u
( ulimit -v 5800000; nice -n 10 $PY nk_cut_second.py table --Ms 1,3,5,7,9,11,13 --dir $O/fresh2 --csv $O/fresh2_table.csv --probe 3 > $O/final_table.log 2>&1; echo "table exit $?" )
diff <(sed -n 1,8p data/nk_cut_second.csv) $O/fresh2_table.csv && echo "table rows identical to data/nk_cut_second.csv (diff exit 0)"
for M in 3 9; do for c in "y0" "original" "deriv --count 3"; do TAILN=2 run $PY cut_second_review_check.py $c --centre $O/fresh2/centre_M$M.json; done; done
TAILN=14 run $PY cut_second_review_check.py columns --centre $O/fresh2/centre_M9.json --all-window
TAILN=3 run $PY cut_second_review_check.py columns --centre $O/fresh2/centre_M9.json --mutate plant
TAILN=3 run $PY cut_second_review_check.py kcheck --centre $O/fresh2/centre_M3.json
TAILN=3 run $PY cut_second_review_check.py kcheck --centre $O/fresh2/centre_M9.json --only "omega+;c(1,0);Y(0,1)"
TAILN=20 run $PY cut_second_review_check.py selftest --dir $O/fresh2
for m in wshift ainv drop early late; do TAILN=2 run $PY nk_cut_second.py verify --centre $O/fresh2/centre_M9.json --mutate $m; done
for m in tabs farj; do TAILN=3 run $PY nk_cut_second.py verify --centre $O/fresh2/centre_M9.json --probe 3 --mutate $m; done
TAILN=3 run $PY nk_cut_second.py verify --centre $O/fresh2/centre_M9.json --probe 3
echo FINAL DONE; date -u
