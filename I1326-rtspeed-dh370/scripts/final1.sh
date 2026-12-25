cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
wait-arriba log --pattern "^done" --existing new/large1.txt
/bin/bash build3.sh new3 quick --features large-sizes --bins
grep -q "build rc 0" new3/build.log || exit 1
N="nice -n 10 new3/shoot/target/quick/rtshoot"
t() { echo "== lanes ${RTLANES:-8} $* $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"; /usr/bin/time -f "%e s wall, %U s user, %M kB, rc %x" $N "$@"; }
{
for k in 8 4 4 8 8 4 4 8; do export RTLANES=$k; t newton states/rt1_D3.05_M64.rts out/l64_$k.rts --jac=f64; done
for k in 8 4 4 8; do export RTLANES=$k; t newton out/n96.rts out/l96_$k.rts --jac=f64; done
unset RTLANES; echo done
} > new3/lanes1.txt 2>&1
S=out/w/s48_3.05.rts
{
echo "#### the false-root rule: the default passes, a bar under the constraint must exit 1"
t newton $S out/c0.rts
t newton $S out/c1.rts --constraint=1e-9
echo "#### a wrong equation must not give the same Delta"
t newton $S out/c2.rts --mutate=coef
t newton $S out/c3.rts --mutate=cone
echo "#### D 4, 6, 10: f64 against the exact Jacobian"
for a in a4 a6 a10; do t newton states/$a.rts out/c_$a-f.rts --jac=f64; t newton states/$a.rts out/c_$a-d.rts --jac=full; done
echo "#### quad-double"
t newton $S out/cq.rts --prec=q
echo done
} > new3/checks1.txt 2>&1
