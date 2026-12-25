source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
L=$O/ladder9; S=$O/states12; mkdir -p $S; cd $C
date -u; PYTHONPATH=$C nice -n 10 $P $O/scripts/low.py $S $HOME/Source/out-1326n9/raw/I361-ladder-dh610/seed2_D45.npz; echo "rc=$?"; date -u
T=$R/table
A="1=$S/i1_D74.npz 2=$S/i2_D74.npz 3=$R/bl74_3.npz 4=$R/bl74_4.npz 5=$R/bl74_5.npz 6=$T/i6_D74_25_130.npz 7=$T/i7_D74_25_130.npz 8=$T/i8_D74_25_150.npz"
for m in "" --mutate=known --mutate=parity; do f=data/conv_ninth_check.csv; [ -n "$m" ] && f=$O/check_mutant.csv; nice -n 10 $P ninth_check.py $f $L/i9_D74_21_150.npz $L/i9_D74_25_150.npz $A $m 2>/dev/null || true; echo "check $m done"; done
date -u; nice -n 10 $P -u ninth_walk.py $L/i9_D74_17_150.npz $O/walk9 76,79,83,89,97; echo "rc=$?"; date -u; echo DONE
