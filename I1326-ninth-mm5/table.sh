# the rows of data/conv_ninth.csv: run from anywhere, reads the raw folders
source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=4 OPENBLAS_NUM_THREADS=4
T=$R/table; L=$O/ladder9; cd $C; date -u
A=""; for f in $T/i8_D74_{17_150,21_130,25_150,17_160_a025,17_130_a033}.npz; do A="$A 8=$f"; done
for D in 76 79 83 89 97 110 130; do A="$A 8=$O/walk8/D$D.npz 8=$O/walk8m21/D$D.npz"; done
for f in 17_150 17_170 21_150 25_150 17_170_a028 17_150_a033; do A="$A 9=$L/i9_D74_$f.npz"; done
for D in 76 79 83 89 97; do A="$A 9=$O/walk9/D$D.npz"; done
nice -n 10 $P -u ninth_table.py data/conv_ninth.csv $A; echo rc=$?; date -u; echo DONE
