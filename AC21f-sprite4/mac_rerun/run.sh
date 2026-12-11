#!/bin/bash
# Mac rerun of ac21f's checks; from the review worktree's root
S=SCRATCH
R=$S/r21f; PY=VENV/bin/python; F=solver/proof/implosion_r_enclose.py
cd $S/w21f || exit 9
run() { name=$1; want=$2; shift 2; t0=$(date +%s); nice -n 10 "$@" > $R/$name.log 2>&1; rc=$?
  ok=BAD; [ $rc -eq $want ] && ok=OK; echo "$name rc $rc want $want $ok $(( $(date +%s)-t0 )) s" >> $R/summary.txt; }
mutrun() { name=$1; want=$2; spec=$3; shift 3; t0=$(date +%s); MYMUT="$spec" nice -n 10 $PY $R/enclose_mut.py "$@" > $R/$name.log 2>&1; rc=$?
  ok=BAD; [ $rc -eq $want ] && ok=OK; echo "$name rc $rc want $want $ok $(( $(date +%s)-t0 )) s" >> $R/summary.txt; }
: > $R/summary.txt
run la_sites 0 $PY solver/proof/check_la_sites.py
run enclose 0 $PY $F enclose --center $R/orig_centre.json --out $R/mac_enclose.json
run selftest 0 $PY $F selftest
run plant 0 $PY $F enclose --center $R/orig_centre.json --plant 1.0790 --displace 3e-11 --box 1e-10
run expectfail 0 $PY $F enclose --center $R/orig_centre.json --mutate slowfast --expect-fail
mutrun m01_E_x0.1 1 E=1/10 enclose --center $R/orig_centre.json --theta_s 100
mutrun m09_R_x0.99 1 R=99/100 enclose --center $R/orig_centre.json --theta_s 100
mutrun m17_B_x0.1 1 B=1/10 enclose --center $R/orig_centre.json --theta_s 100
mutrun m21_dsub 1 dsub=-1 enclose --center $R/orig_centre.json --theta_s 100
mutrun own_E_x0.9 1 E=9/10 enclose --center $R/orig_centre.json --theta_s 100
mutrun own_none 0 "" enclose --center $R/orig_centre.json --theta_s 100
echo "done $(date -u +%H:%M)" >> $R/summary.txt
