cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
wait-arriba log --pattern "^done" --existing new4/table.txt
r() { echo "== $* $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"; /usr/bin/time -f "%e s wall, %U s user, %M kB" nice -n 10 "$@"; echo "rc $?"; }
X=new4/shoot/target/quick/rtshoot; Y=new4/shoot/target/release/rtshoot
N8=0.05,0.15,0.28,0.42,0.56,0.7,0.82,0.91
{
echo "#### the same M 48 solution, on nodes nearer both ends"
$X regrid out/w/s48_3.05.rts out/n64.rts --M=64 --nodes=$N8
r $X resid out/t64.rts
r $X resid out/n64.rts
r $X newton out/n64.rts out/v64.rts --jac=f64
echo "#### only one end's node moved"
$X regrid out/w/s48_3.05.rts out/n64c.rts --M=64 --nodes=0.05,0.15,0.3,0.4,0.5,0.6,0.7,0.8
$X regrid out/w/s48_3.05.rts out/n64l.rts --M=64 --nodes=0.1,0.2,0.3,0.45,0.6,0.72,0.82,0.91
r $X newton out/n64c.rts out/v64c.rts --jac=f64
r $X newton out/n64l.rts out/v64l.rts --jac=f64
echo "#### M 192 from the same solution on nodes with z 17.7 and 15.9"
$X regrid out/w/s48_3.05.rts out/n192.rts --M=192 --nodes=0.025,0.1,0.22,0.36,0.51,0.66,0.8,0.9,0.955
r $X newton out/n192.rts out/v192.rts --jac=f64
echo done
} > new4/nodes.txt 2>&1
/bin/bash build5.sh new4 release --features large-sizes --bins
cp new4/build.log new4/build_release.log
{
for k in $X $Y $Y $X $X $Y; do r $k newton out/n64.rts out/p64.rts --jac=f64; done
for k in $X $Y $Y $X; do r $k newton out/t96.rts out/p96.rts --jac=f64; done
echo done
} > new4/profiles.txt 2>&1
