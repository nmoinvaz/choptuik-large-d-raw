#!/bin/bash
# sample 13 first with nk_point.py of wip/i361-nk-skip (zero rows left out, the chain on the moduli in real numbers), then the other 26, the join and the controls
O=$HOME/Source/out-361s2box; DIR=$O/box10002; export PATH=$HOME/.local/bin:/usr/bin:/bin; cd $HOME/Source/choptuik-361s2skip/solver/inner_conv || exit 1
P=$HOME/Source/venv-1326n/bin/python; OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
B="0 1/10000 9 $DIR 90 41 27"; L=$O/b4; mkdir -p $L
rc() { echo "$1 rc $2 $(date -u +%T)" >> $L/b.rc; }
sam() { [ -s $DIR/s27_$1.npz ] && { rc s$1.kept 0; return; }; wait-arriba mem --available-above 14GiB --for 60s --interval 20s --timeout 6h > /dev/null 2>&1 || { rc s$1.nomem 3; return; }
  OPENBLAS_NUM_THREADS=$2 OMP_NUM_THREADS=$2 nice -n 12 /usr/bin/time -v $P -u nk_box.py sample $B $1 $OPT > $L/s$1.log 2>&1; rc s$1 $?; }
judge() { $P - $L/s$1.log <<'PY'
import re, sys
t = open(sys.argv[1]).read(); f = lambda p: float(re.search(p, t)[1]); near, R, a, b = f(r"near columns ([\d.e+-]+)"), f(r"; R ([\d.e+-]+)"), f(r"tau ([\d.e+-]+),"), f(r"tau [\d.e+-]+, ([\d.e+-]+)")
ok = near <= 0.69 and R <= 2e-16 and a <= 0.035; print(f"near {near} R {R} tau {a} {b}: {'GO' if ok else 'STOP'}"); sys.exit(not ok)
PY
}
git log -1 --format=%h > $L/b.rc
sam 13 4; judge 13 >> $L/b.rc 2>&1; r=$?; rc pilot $r; [ $r = 0 ] || { echo "s2box_b4 end" >> $L/b.rc; exit 1; }
export -f sam rc; export O DIR P OPT B L
printf '%s\n' 0 26 6 20 3 23 9 17 1 25 2 24 4 22 5 21 7 19 8 18 10 16 11 15 12 14 | xargs -P 3 -I{} bash -c 'sam {} 1'
n=$(ls $DIR/s27_?.npz $DIR/s27_??.npz 2>/dev/null | wc -l); rc samples_$n $((n != 27)); echo "s2box_b4 end" >> $L/b.rc
