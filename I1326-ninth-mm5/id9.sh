# both states of 9 near D 200 continued in small steps: from below (D 74) and from above (D = infinity)
source ~/Source/out-1326n9/nenv.sh
$PY ladder_series.py walk $N/s/cmp9u 9 130 17 185 200 212 225 250 --single --points=3 --from=$N/s/up9/s9_D120_M17_J130.npz,$N/s/up9/s9_D140_M17_J130.npz,$N/s/up9/s9_D170_M17_J130.npz
$PY ladder_series.py walk $N/s/cmp9d 9 130 17 185 170 155 140 --single --points=3 --from=$N/s/down9/s9_D250_M17_J130.npz,$N/s/fix9/s9_D225_M17_J130.npz,$N/s/fix9/s9_D200_M17_J130.npz
echo DONE
