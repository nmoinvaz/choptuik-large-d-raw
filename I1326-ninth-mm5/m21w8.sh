source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
W=$O/walk8m21; mkdir -p $W; cd $C; date -u
for D in 76 130 97 83 110 89 79; do
  echo "=== D $D"; nice -n 10 $P -u ninth_lift.py $O/walk8/D$D.npz 21:150 $W/D${D}_tail.npz
  nice -n 10 $P -u conv_fast.py weak2 solve $W/D${D}_tail.npz --out=$W/D$D.npz; echo "rc=$? D $D"; date -u
done
echo DONE
