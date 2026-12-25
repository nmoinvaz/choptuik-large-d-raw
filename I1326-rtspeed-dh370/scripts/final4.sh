cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
wait-arriba log --pattern "^done" --existing new3/checks1.txt
/bin/bash build5.sh new4 quick --features large-sizes --bins
grep -q "build rc 0" new4/build.log || exit 1
cp new4/build.log new4/build_quick.log
r() { echo "== $* $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"; /usr/bin/time -f "%e s wall, %U s user, %M kB" nice -n 10 "$@"; echo "rc $?"; }
X=new4/shoot/target/quick/rtshoot; Y=new4/shoot/target/release/rtshoot
N8=0.05,0.15,0.28,0.42,0.56,0.7,0.82,0.91; N9=0.04,0.13,0.25,0.38,0.52,0.66,0.79,0.88,0.93
{
$X regrid out/w/s48_3.05.rts out/t64.rts --M=64
$X regrid out/w/s48_3.05.rts out/t96.rts --M=96 --nodes=$N8
$X regrid out/w/s48_3.05.rts out/t128.rts --M=128 --nodes=$N8
$X regrid out/w/s48_3.05.rts out/t192.rts --M=192 --nodes=$N9
r $X newton states/rt1_D3.05_M48.rts out/u48.rts --jac=f64
for m in 64 96 128 192; do r $X newton out/t$m.rts out/u$m.rts --jac=f64; done
echo done
} > new4/table.txt 2>&1
/bin/bash build5.sh new4 release --features large-sizes --bins
cp new4/build.log new4/build_release.log
{
for k in $X $Y $Y $X $X $Y; do r $k newton out/t64.rts out/p64.rts --jac=f64; done
for k in $X $Y $Y $X; do r $k newton out/t96.rts out/p96.rts --jac=f64; done
echo done
} > new4/profiles.txt 2>&1
