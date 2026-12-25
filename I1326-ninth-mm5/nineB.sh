# first the walk of 9 from below up to D 1000, then its rows
source ~/Source/out-1326n9/nenv.sh
$PY ladder_series.py walk $N/s/cmp9u 9 130 17 250 360 519 747 1000 --single --points=3 --from=$N/s/up9/s9_D200_M17_J130.npz,$N/s/cmp9u/s9_D212_M17_J130.npz,$N/s/cmp9u/s9_D225_M17_J130.npz
cd ~/Source/out-1326n9; bash nine.sh 1000:cmp9u 120:up9 105:up9
source ~/Source/out-1326n9/nenv.sh
$PY ladder_series.py jrow $N/s/j9 9 100000 --from=$N/s/hi9a --dJ=-30
$PY ladder_series.py jrow $N/s/j9 9 74 --from=$N/s/acc --dJ=-30
echo ALL
