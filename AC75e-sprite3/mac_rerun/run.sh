#!/bin/bash
# Mac rerun of ac75e's checks; from solver/harmony/implosion/nr2 of the review worktree
S=SCRATCH
export NR2_RAW=RAW/AC75d-sprite3
SR=SPRITE_RAW
R=$S/r75e; PY=VENV/bin/python
mkdir -p $R/paths $R/tables
cd $S/w75e/solver/harmony/implosion/nr2 || exit 9
run() { name=$1; want=$2; shift 2; t0=$(date +%s); nice -n 10 "$@" > $R/$name.log 2>&1; rc=$?
  ok=BAD; [ $rc -eq $want ] && ok=OK; echo "$name rc $rc want $want $ok $(( $(date +%s)-t0 )) s" >> $R/summary.txt; }
: > $R/summary.txt
run arbcheck 0 $PY lpath.py arbcheck
run controls 0 $PY lpath_controls.py
run controls_selftest 0 $PY lpath_controls.py selftest
run l0 0 $PY lpath.py l0
run l0_coupling0 1 $PY lpath.py l0 --mutate=coupling0
run l0_qshift 1 $PY lpath.py l0 --mutate=qshift
run tables_sprite 0 $PY lpath_tables.py $SR --out $R/tables
run pert 0 $PY lpath_pert.py $SR
run pert_mut 1 $PY lpath_pert.py $SR --mutate=dcoupling
run first_check 0 $PY lpath_first_check.py $SR
run first_check_shift 1 $PY lpath_first_check.py $SR --shift 1e-6
run follow_A_151 0 $PY lpath.py follow --path A --Np 151 --js 23 --out $R/paths/path_A_N151.jsonl
run follow_B_151 0 $PY lpath.py follow --path B --Np 151 --js 23 --out $R/paths/path_B_N151.jsonl
echo "done $(date -u +%H:%M)" >> $R/summary.txt
