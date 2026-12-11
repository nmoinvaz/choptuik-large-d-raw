#!/bin/bash
# Mac rerun of ac65b's checks; from solver/harmony/magnetism of the review worktree
S=SCRATCH
R=$S/r65b; PY=VENV/bin/python
O=SPRITE_OUT
cd $S/w65b/solver/harmony/magnetism || exit 9
run() { name=$1; want=$2; shift 2; t0=$(date +%s); nice -n 10 "$@" > $R/$name.log 2>&1; rc=$?
  ok=BAD; [ $rc -eq $want ] && ok=OK; echo "$name rc $rc want $want $ok $(( $(date +%s)-t0 )) s" >> $R/summary.txt; }
: > $R/summary.txt
run symbolic 0 $PY wavemap_symbolic.py
run symbolic_mut 1 $PY wavemap_symbolic.py --mutate=eqn
run spec_A 0 $PY wavemap_spectrum.py run --ds 3,4,5,6,7,8,9,10,11,12,20,50,100 --dps 40 --N 150 --zm 0.5 --procs 4 --out $R/spec_A.json
run spec_cmp 0 $PY wavemap_spectrum.py compare $R/spec_A.json $O/final_spec_B.json
run spec_mut 1 $PY wavemap_spectrum.py run --ds 3,6,20,100 --dps 40 --N 150 --zm 0.5 --procs 4 --mutate=coef
run crosscheck 0 $PY wavemap_spectrum.py crosscheck --ds 3,4,6 --dps 40 --n 140 --ref $R/spec_A.json --nroots 2
run order0 0 $PY wavemap_hierarchy.py order0 --dps 450 --Nlam 130 --out $R/zeros_N130.json
run order0_mut 1 $PY wavemap_hierarchy.py order0 --dps 450 --Nlam 130 --mutate=coef
run planted 0 $PY wavemap_hierarchy.py planted --K 9 --N 100 --dps 400
run planted_mut 1 $PY wavemap_hierarchy.py planted --K 9 --N 100 --dps 400 --mutate=b1
run gauge 0 $PY wavemap_hierarchy.py gauge --K 9 --N 100 --dps 400
run residual 0 $PY wavemap_hierarchy.py residual --form delta --zeros $O/zeros_N400.json --branch 1 --K 9 --N 100 --dps 400
run residual_mut 1 $PY wavemap_hierarchy.py residual --form delta --zeros $O/zeros_N400.json --branch 1 --K 9 --N 100 --dps 400 --mutate=coef
run diverge 0 $PY wavemap_hierarchy.py diverge --form eps --zeros $O/zeros_N400.json --branch 1 --dps 1200
run closed 0 $PY wavemap_closed.py --check=$O/hier_B_b4_delta.json
run closed_mut 1 $PY wavemap_closed.py --mutate=coef
run compare 0 $PY wavemap_compare.py --specA $O/spec_A.json --specB $O/spec_B.json --hierA "$O/hier_A_b{b}_{f}.json" --hierB "$O/hier_B_b{b}_{f}.json"
run compare_mut 1 $PY wavemap_compare.py --specA $O/spec_A.json --specB $O/spec_B.json --hierA "$O/hier_A_b{b}_{f}.json" --hierB "$O/hier_B_b{b}_{f}.json" --mutate=lam1
run tail_planted 0 $PY wavemap_tail.py planted
run tail_planted_mut 1 $PY wavemap_tail.py planted --mutate=noextrap
run collision_scan 1 $PY wavemap_spectrum.py run --ds -5.5,-5.47,-5.46,-5.43 --dps 40 --N 150 --zm 0.5 --procs 4 --lo -4.62 --hi -4.38 --step 0.0004
echo "done $(date -u +%H:%M)" >> $R/summary.txt
