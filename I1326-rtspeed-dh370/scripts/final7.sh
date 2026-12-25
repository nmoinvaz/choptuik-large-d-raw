cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
wait-arriba log --pattern "^done" --existing new4/profiles.txt
/bin/bash build6.sh new5 quick --features large-sizes --bins
grep -q "build rc 0" new5/build.log || exit 1
r() { echo "== $* $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"; /usr/bin/time -f "%e s wall, %U s user, %M kB" timeout 240 nice -n 10 "$@"; echo "rc $?"; }
O=new4/shoot/target/quick/rtshoot; X=new5/shoot/target/quick/rtshoot
{
echo "#### D 3.3, M 96 from M 64: old nodes in the old build, the refusal, the placed nodes"
r $O regrid states/low/rt1_D3.3_M64.rts out/k96old.rts --M=96
r $O newton out/k96old.rts out/k96olds.rts --jac=f64
r $X newton out/k96old.rts out/k96x.rts
r $X regrid states/low/rt1_D3.3_M64.rts out/k96.rts --M=96
r $X newton out/k96.rts out/k96s.rts --jac=f64
echo "#### a wrong equation is now called a false root"
r $X newton out/w/s48_3.05.rts out/c2b.rts --mutate=coef
echo "#### good states stay solved"
for f in u48 v64 u96 u128 v192; do r $X newton out/$f.rts out/good.rts; done
for a in a4 a6 a10; do r $X newton states/$a.rts out/good.rts --jac=f64; done
echo "#### the placed nodes at M 192, from the M 48 solution"
r $X regrid out/w/s48_3.05.rts out/k192.rts --M=192
r $X newton out/k192.rts out/k192s.rts --jac=f64
echo done
} > new5/rule.txt 2>&1
{
for k in 4 8 8 4 4 8; do r $X newton out/g128.rts out/l128b_$k.rts --jac=f64 --lanes=$k; done
for k in 8 4; do r $X newton out/k192.rts out/l192b_$k.rts --jac=f64 --lanes=$k; done
echo done
} > new5/lanes2.txt 2>&1
