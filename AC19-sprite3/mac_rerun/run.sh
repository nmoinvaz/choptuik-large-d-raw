#!/bin/bash
# Mac rerun of ac19's checks; from solver/harmony/magnetism of the review worktree
S=SCRATCH
R=$S/r19; PY=VENV/bin/python
cd $S/w19/solver/harmony/magnetism || exit 9
run() { name=$1; want=$2; shift 2; t0=$(date +%s); nice -n 10 "$@" > $R/$name.log 2>&1; rc=$?
  ok=BAD; [ $rc -eq $want ] && ok=OK; echo "$name rc $rc want $want $ok $(( $(date +%s)-t0 )) s" >> $R/summary.txt; }
: > $R/summary.txt
run control 0 $PY ym_ss.py control
run control_mut 1 $PY ym_ss.py control --mutate=coef
run roots_control 0 $PY ym_ss.py roots-control
run polys 0 $PY ym_ss.py polys 20
run compare 0 $PY ym_ss.py compare 11 13 15 --out=$R/compare_d11-15.jsonl
run compare_mut 1 $PY ym_ss.py compare 11 --mutate=coef
run exact 0 $PY ym_largeD.py exact 60
run blind_plus0 0 $PY ym_largeD.py blind + 0
run blind_plus0_mut 1 $PY ym_largeD.py blind + 0 --mutate=coef
run radius_plus0 1 $PY ym_largeD.py radius + 0
run radius_rho 1 $PY ym_largeD.py radius + 0 --mutate=rho
run roots_script 0 $PY ym_explicit_roots.py
echo "done $(date -u +%H:%M)" >> $R/summary.txt
