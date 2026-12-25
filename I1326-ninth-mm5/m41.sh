# M 41 at D 250 and 74 for solutions 5 and 6, from the M 33 states (6 at D 74: M 33 first)
source ~/Source/out-1326n9/nenv.sh
$PY ladder_series.py climb $N/s/r5 5 250 $N/s/r5/s5_D250_M33_J130.npz 130 33 41
$PY ladder_series.py climb $N/s/r6 6 250 $N/s/r6/s6_D250_M33_J130.npz 130 33 41
$PY ladder_series.py climb $N/s/acc 5 74 $N/s/acc/s5_D74_M33_J160.npz 160 33 41
$PY ladder_series.py climb $N/s/D74 6 74 $N/s/D74/s6_D74_M25_J200.npz 200 25 33 41
echo DONE
