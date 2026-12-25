source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
L=$O/ladder9; S=$O/states12; T=$R/table; mkdir -p $S $O/walk9m21; cd $C; date -u
PYTHONPATH=$C nice -n 10 $P $O/scripts/low.py $S $HOME/Source/out-1326n9/seed2_D45.npz; echo "rc=$?"; date -u
A="1=$S/i1_D74.npz 2=$S/i2_D74.npz 3=$R/bl74_3.npz 4=$R/bl74_4.npz 5=$R/bl74_5.npz 6=$T/i6_D74_25_130.npz 7=$T/i7_D74_25_130.npz 8=$T/i8_D74_25_150.npz"
for m in none known parity; do f=data/conv_ninth_check.csv; x=""; [ $m != none ] && { f=$O/check_mutant_$m.csv; x=--mutate=$m; }; echo "=== check $m"; nice -n 10 $P ninth_check.py $f $L/i9_D74_21_150.npz $L/i9_D74_25_150.npz $A $x; echo "rc=$?"; done
date -u
for D in 76 79 83; do
  echo "=== D $D"; nice -n 10 $P -u ninth_lift.py $O/walk9/D$D.npz 21:150 $O/walk9m21/D${D}_tail.npz
  nice -n 10 $P -u conv_fast.py weak2 solve $O/walk9m21/D${D}_tail.npz --out=$O/walk9m21/D$D.npz; echo "rc=$? D $D"; date -u
done
echo DONE
