cd /Users/nathan/Source/out-361/b4/repo/solver/inner_conv || exit 1
export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2; P=/Users/nathan/Source/venv-1128m/bin/python; B=/Users/nathan/Source/out-361/b4/box4; L=/Users/nathan/Source/out-361/b4/logs2; mkdir -p $L
date -u > $L/start
for k in 0 1 2 3 4 5 6 7 8 9 10 11; do
  nice -n 10 $P -u nk_box.py inverse 21/6250 1/198 12 $B 76 31 $k --Jc=130 --Mc=71 --M2=33 --d1=28 --rho=41/1024 > $L/X$k.log 2>&1 &
  [ $(((k + 1) % 3)) = 0 ] && wait
done; wait; echo "inverses $(date -u +%H:%M)" >> $L/rc
nice -n 10 $P -u nk_box.py poly 21/6250 1/198 12 $B 76 31 --Jc=130 --Mc=71 --M2=131 --dN=170 --d1=28 --rho=41/1024 > $L/poly.log 2>&1; echo "poly rc $? $(date -u +%H:%M)" >> $L/rc
for i in 0 2 27 54; do (nice -n 10 $P -u nk_box.py sample 21/6250 1/198 12 $B 76 31 55 $i --Jc=130 --Mc=71 --M2=131 --dN=170 --d1=28 --rho=41/1024 > $L/s$i.log 2>&1; echo "sample $i rc $? $(date -u +%H:%M)" >> $L/rc) & done; wait
echo "b4 end $(date -u +%H:%M)" >> $L/rc
