# inf digits and (b), (a)
source ~/Source/out-1326n9/nenv.sh; date -u
$PY ladder_n.py from $R/walk6c/Dinf.npz $N/c/inf6.txt
for x in ladder_newton ladder_newton_n; do /usr/bin/time -p $B/$x $N/c/inf6.txt $N/c/inf6_$x.txt $([ $x = ladder_newton_n ] && echo 0) 0 1 > $N/c/inf6_$x.log 2>&1; tail -n 5 $N/c/inf6_$x.log; done
cmp $N/c/inf6_ladder_newton.txt $N/c/inf6_ladder_newton_n.txt && echo "SAME digits at n = infinity"
T=$R/table
run() { echo "== $1 D $3"; $PY ladder_n.py from $2 $N/c/$1.txt; $PY ladder_n.py solve $N/c/$1.txt $N/c/$1.npz $3; $PY ladder_n.py residual $N/c/$1.npz $2; date -u; }
run s7_D74 $T/i7_D74_25_130.npz 74
run s8_D74 $T/i8_D74_25_150.npz 74
run s6_D74 $T/i6_D74_17_130.npz 74
run s9_D74 $O/ladder9/i9_D74_17_170.npz 74
run s7_D66 $T/i7_D66_29_130.npz 66
run s8_D130 $O/walk8m21/D130.npz 130
run s9_D97 $O/walk9/D97.npz 97
echo DONE
