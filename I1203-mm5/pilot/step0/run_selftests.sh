#!/bin/bash
# step 0: the environment's selftests and controls (interpreter ~/venv-i1157, code origin/main 0ba3e99b)
cd ~/Source/choptuik-i1203/hp
P=~/venv-i1157/bin/python
run() { s=$(date +%s); nice -n 10 $P -u "$@" > /tmp/st.out 2>&1; rc=$?; echo "rc $rc : $* : $(( $(date +%s) - s )) s : $(tail -1 /tmp/st.out | cut -c1-220)"; }
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
run tau_map_gain.py selftest
run tau_map_gain.py selftest --mutate gp
for m in lo parity dps40 inverse phase_gp lenient unbound; do run tau_map_gain.py selftest --mutate $m; done
run mode_matched.py toy
run mode_matched.py toy --mutate=shift
run mode_matched_bracket.py selftest
run mode_matched_bracket.py selftest --mutate=shift
run raw_out.py --selftest
run raw_out.py --selftest --mutate=accept_any
echo "end $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
