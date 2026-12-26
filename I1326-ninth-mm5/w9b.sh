# the walk of 9 below D 100 at M 25 J 210
source ~/Source/out-1326n9/nenv.sh; export LADDER_THREADS=1; O=$N/low/w9; F=$O/s9_D269.667_M17_J130_a0.028.txt,$O/s9_D200_M17_J130_a0.028.txt,$O/s9_D138.713_M17_J130_a0.028.txt
$PY ladder_low.py walk $O 9 25 210 0.028 100 81 74 63 55 50 46 --from=$F; echo DONE
