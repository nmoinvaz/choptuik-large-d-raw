source ~/Source/out-1326n9/nenv.sh; date -u
for x in ladder_newton8 ladder_newton_n8; do a="$N/c/inf6.txt $N/c/inf6_$x.txt"; [ $x = ladder_newton_n8 ] && a="$a 0"; $B/$x $a 0 1 > $N/c/inf6_$x.log 2>&1; tail -n 2 $N/c/inf6_$x.log; done
cmp $N/c/inf6_ladder_newton8.txt $N/c/inf6_ladder_newton_n8.txt && echo "SAME digits at n = infinity"; date -u
echo "== control"; for p in "s7_D74 74" "s8_D130 130"; do set -- $p; $PY ladder_n.py solve $N/c/$1.txt $N/c/mut_$1.npz $2 --exe=$B/ladder_newton_n_mut; $PY ladder_n.py residual $N/c/mut_$1.npz; echo rc=$?; done; date -u; echo DONE
