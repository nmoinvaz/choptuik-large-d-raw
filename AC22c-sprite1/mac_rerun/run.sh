#!/bin/bash
# Mac rerun of ac22c's checks; from solver/harmony/brownian of the review worktree
S=SCRATCH
O=SPRITE_OUT
B=SPRITE_OUT_22B/an/three/b_0.05.csv
R=$S/r22c; PY=VENV/bin/python
cd $S/w22c/solver/harmony/brownian || exit 9
run() { name=$1; want=$2; shift 2; t0=$(date +%s); nice -n 10 "$@" > $R/$name.log 2>&1; rc=$?
  ok=BAD; [ $rc -eq $want ] && ok=OK; echo "$name rc $rc want $want $ok $(( $(date +%s)-t0 )) s" >> $R/summary.txt; }
: > $R/summary.txt
run symbolic 0 $PY large_d_symbolic.py
run symbolic_mut_geom 0 $PY large_d_symbolic.py --mutate=geom
run symbolic_mut_alpha1 0 $PY large_d_symbolic.py --mutate=alpha1
run hier_mac 0 $PY large_d_hierarchy.py 14 900 900 64 0.5 --out=$R/hier_mac.csv
run hier_mut_geom 0 $PY large_d_hierarchy.py 6 500 600 64 0.5 --mutate=geom
run identify 0 $PY identify_rational.py $O/hier/hierB2.csv $O/hier/hierC2.csv --tol=1e-40 --qmax=15 --csv=$R/rational_sprite.csv
run identify_mac 0 $PY identify_rational.py $R/hier_mac.csv $O/hier/hierC2.csv --tol=1e-40 --qmax=15 --csv=$R/rational_mac.csv
run identify_mut 0 $PY identify_rational.py $O/hier/hierB2.csv $O/hier/hierC2.csv --tol=1e-40 --qmax=15 --mutate=digit
run realD 0 $PY check_series_realD.py
run realD_mut 0 $PY check_series_realD.py --mutate=a7
run pslq 0 $PY large_d_pslq.py
run pslq_mut 0 $PY large_d_pslq.py --mutate=digit
run real_M128 0 $PY series_reexpand.py 0.05 0.04 128 $O/cc/c050_r040_M128_final.jsonl $R/series_step4.csv --Kcap=125 --kmax=12 --subset_compare=$B --routeB=$O/hier/hierB2.csv --routeB_err=$O/hier/hierC2.csv
run dyadic6 0 $PY dyadic_check.py $R/series_step4.csv --kmax=6
run dyadic6_mut 1 $PY dyadic_check.py $R/series_step4.csv --kmax=6 --mutate=a4
run planted_sqrt 0 $PY series_reexpand.py 0.05 0.04 128 $O/cc/c050_r040_M128_final.jsonl $R/planted_sqrt.csv --Kcap=125 --planted=sqrt
run planted_shift5 0 $PY series_reexpand.py 0.05 0.04 128 $O/cc/c050_r040_M128_final.jsonl $R/planted_shift.csv --Kcap=125 --planted=sqrt --mutate=shift
echo "done $(date -u +%H:%M)" >> $R/summary.txt
