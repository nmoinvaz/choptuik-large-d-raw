#!/bin/bash
# steps 4 to 6 of I361-361s2box/commands_box10002.md: the middle sample as the pilot, then the other 26, the join and the controls
O=$HOME/Source/out-361s2box; DIR=$O/box10002; export PATH=$HOME/.local/bin:/usr/bin:/bin; cd $HOME/Source/choptuik-361s2box/solver/inner_conv || exit 1
P=$HOME/Source/venv-1326n/bin/python; OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14"
B="0 1/10000 9 $DIR 90 41 27"
rc() { echo "$1 rc $2 $(date -u +%T)" >> $O/b.rc; }
sam() { [ -s $DIR/s27_$1.npz ] && { rc s$1.kept 0; return; }; wait-arriba mem --available-above 14GiB --for 60s --interval 20s --timeout 6h > /dev/null 2>&1 || { rc s$1.nomem 3; return; }
  OPENBLAS_NUM_THREADS=$2 OMP_NUM_THREADS=$2 nice -n 12 /usr/bin/time -v $P nk_box.py sample $B $1 $OPT > $O/s$1.log 2>&1; rc s$1 $?; }
judge() { $P - $O/s$1.log <<'PY'
import re, sys
t = open(sys.argv[1]).read(); f = lambda p: float(re.search(p, t)[1]); near, R, a, b = f(r"near columns ([\d.e+-]+)"), f(r"; R ([\d.e+-]+)"), f(r"tau ([\d.e+-]+),"), f(r"tau [\d.e+-]+, ([\d.e+-]+)")
ok = near <= 0.70 and R <= 2e-16 and a <= 0.02; print(f"near {near} R {R} tau {a} {b}: {'GO' if ok else 'STOP'}"); sys.exit(not ok)
PY
}
git log -1 --format=%h > $O/b.rc
wait-arriba log --pattern "^s2box_a end|^STOP_" --existing --interval 60s --timeout 12h $O/a.rc > /dev/null 2>&1
grep -q "^s2box_a end" $O/a.rc && [ -s $DIR/poly.json ] && [ -s $DIR/X.npy ] || { rc STOP_poly 1; exit 1; }
grep "Y_m" $O/poly.log >> $O/b.rc
sam 13 4; judge 13 >> $O/b.rc 2>&1; r=$?; rc pilot $r; [ $r = 0 ] || { echo "s2box_b end" >> $O/b.rc; exit 1; }
export -f sam rc; export O DIR P OPT B
printf '%s\n' 0 26 6 20 3 23 9 17 1 25 2 24 4 22 5 21 7 19 8 18 10 16 11 15 12 14 | xargs -P 4 -I{} bash -c 'sam {} 1'
n=$(ls $DIR/s27_?.npz $DIR/s27_??.npz 2>/dev/null | wc -l); rc samples_$n $((n != 27)); [ $n = 27 ] || { echo "s2box_b end" >> $O/b.rc; exit 1; }
OPENBLAS_NUM_THREADS=2 nice -n 12 $P nk_box.py join $B $OPT > $O/join.log 2>&1; rc join $?
for m in center inverse0; do
  nice -n 12 $P nk_box.py sample $B 0 $OPT --mutate=$m > $O/s0_$m.log 2>&1; rc s0_$m $?
  for i in $(seq 1 26); do cp $DIR/s27_$i.npz $DIR/s27_$i$m.npz; done
  nice -n 12 $P nk_box.py join $B $OPT --mutate=$m > $O/join_$m.log 2>&1; rc join_$m.want1 $?; done
echo "s2box_b end" >> $O/b.rc
