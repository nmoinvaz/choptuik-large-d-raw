# (c) solution 1 at D 250 against the direct solve 1.68495520594156036 (hp/data/delta_all.csv), M growing
source ~/Source/out-1326n9/nenv.sh; date -u
prev=$O/states12/i1_D74.npz
for D in 120 250; do $PY ladder_n.py from $prev $N/c/one_$D.txt; $PY ladder_n.py solve $N/c/one_$D.txt $N/c/one_D$D.npz $D; prev=$N/c/one_D$D.npz; done
for MJ in "13 60" "17 60" "21 70" "25 70" "29 80" "33 90" "21 90"; do set -- $MJ
  $PY ladder_n.py from $N/c/one_D250.npz $N/c/one.txt --M=$1 --J=$2; $PY ladder_n.py solve $N/c/one.txt $N/c/one_D250_$1_$2.npz 250; $PY ladder_n.py residual $N/c/one_D250_$1_$2.npz; date -u; done
echo "== control"; $PY ladder_n.py from $N/c/one_D250.npz $N/c/one.txt --M=21 --J=70; $PY ladder_n.py solve $N/c/one.txt $N/c/mut_one.npz 250 --exe=$B/ladder_newton_n_mut; $PY ladder_n.py residual $N/c/mut_one.npz; echo rc=$?
echo DONE
