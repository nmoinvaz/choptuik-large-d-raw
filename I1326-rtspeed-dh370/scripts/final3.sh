cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
/bin/bash build4.sh new3 quick --features large-sizes --bins
grep -q "build rc 0" new3/build.log || exit 1
X="nice -n 10 new3/shoot/target/quick/rtshoot"; O="nice -n 10 new/shoot/target/quick/rtshoot"
r() { echo "== lanes ${RTLANES:-8} $* $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"; /usr/bin/time -f "%e s wall, %U s user, %M kB" "$@"; echo "rc $?"; }
W="states/s2/D3.067500000000008.rts states/s2/D3.0775000000000077.rts states/s2/D3.0975000000000077.rts states/s2/D3.1175000000000077.rts --to=3.0375 --step=0.01 --max_step=0.01 --min_step=0.0003 --theta=0.9 --top=1 --constraint=1 --order=6"
{
echo "#### the solve's end at the floor: before, after, and the control, solution 2"
r $O walk out/w/f_old $W --reuse=0
r $X walk out/w/f_new $W
$X regrid states/s2/D3.067500000000008.rts out/s2g128.rts --M=128
r $O newton out/s2g128.rts out/s2s128_old.rts --jac=f64
r $X newton out/s2g128.rts out/s2s128_new.rts --jac=f64
r $X walk out/w/f_early $W --mutate=early
echo done
} > new3/floor1.txt 2>&1
{
for k in 8 4 4 8 8 4 4 8; do export RTLANES=$k; r $X newton states/rt1_D3.05_M64.rts out/l64_$k.rts --jac=f64; done
for k in 8 4 4 8; do export RTLANES=$k; r $X newton out/n96.rts out/l96_$k.rts --jac=f64; done
for k in 8 4; do export RTLANES=$k; r $X newton out/g128.rts out/l128_$k.rts --jac=f64; done
unset RTLANES; echo done
} > new3/lanes1.txt 2>&1
{
for a in halves dense fft halves fft; do
  echo "== bench M 192 $a $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"
  timeout 100 nice -n 10 new3/shoot/target/quick/examples/bench out/s192.rts --mat=$a | grep --line-buffered "FFT\|unknowns\|eight"
done; echo done
} > new3/fft1.txt 2>&1
S=out/w/s48_3.05.rts
{
echo "#### the false-root rule: the default passes, a bar under the constraint must exit 1"
r $X newton $S out/c0.rts
r $X newton $S out/c1.rts --constraint=1e-9
echo "#### a wrong equation must not give the same Delta"
r $X newton $S out/c2.rts --mutate=coef
r $X newton $S out/c3.rts --mutate=cone
echo "#### D 4, 6, 10: f64 against the exact Jacobian"
for a in a4 a6 a10; do r $X newton states/$a.rts out/c_$a-f.rts --jac=f64; r $X newton states/$a.rts out/c_$a-d.rts --jac=full; done
echo "#### quad-double"
r $X newton $S out/cq.rts --prec=q
echo done
} > new3/checks1.txt 2>&1
