source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
L=$O/ladder9; cd $C; date -u
J() { echo "=== jstep $1"; nice -n 10 $P -u conv_fast.py weak2 jstep $L/$1.npz; date -u; }
# H NEW FROM M J: the state lifted, its center rows held with falling weight, then free, then reduced
H() { echo "=== held $1 from $2 M $3 J $4"; PYTHONPATH=$C nice -n 10 $P $O/scripts/prep.py $3 $4 $L/$1_lift 9=$L/$2.npz
  nice -n 10 $P -u ninth_start.py $L/$1.npz 9 9=$L/$1_lift9.npz --W=10:2,1:2,0.01:3 --free=8 --it3=4; echo "rc=$?"; date -u; }
H i9_D74_21_150 i9_D74_17_150 21 150; J i9_D74_21_150
H i9_D74_25_150 i9_D74_21_150 25 150; J i9_D74_25_150
echo DONE
