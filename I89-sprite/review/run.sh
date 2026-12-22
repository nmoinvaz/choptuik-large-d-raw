#!/bin/bash
cd ~/rv89out/run; PY="nice -n 10 $HOME/venv/bin/python -u"; Z=../in/z50_ks320_K620.json; J=join2_krawczyk.py
: > rc.txt
one() { n=$1; shift; s=$(date +%s); /usr/bin/env bash -c "$*" > $n.log 2>&1; echo "$n rc $? $(( $(date +%s) - s )) s" >> rc.txt; }
export -f one; export PY Z J
CERT="$PY $J --certify --state=$Z --K=620 --KF=620 --digits=210 --iters=1"
CHK="$PY $J --check --state=$Z --K=620 --bits=1700 --digits=210"
{
echo "cert200|$CERT --r=1e-200 --bits=1700 --csv=c200.csv"
echo "tail_h|$PY tailtest.py h 300 $Z"
echo "tail_c|$PY tailtest.py c 300 $Z"
echo "check|$CHK"
echo "cert30|$CERT --r=1e-30 --bits=1700 --csv=c30.csv"
echo "certbox|$CERT --r=1e-200 --bits=1700 --mutate=box --csv=cbox.csv"
echo "cert850|$CERT --r=1e-200 --bits=850 --csv=c850.csv"
echo "tail_h_planted|$PY tailtest.py h 300 $Z planted"
for m in centre hsign horizon divisor tail jac state tsign; do echo "mut_$m|$CHK --mutate=$m"; done
} | xargs -P 6 -d '\n' -I{} bash -c 'l="{}"; one "${l%%|*}" "${l#*|}"'
echo "all done $(date -u +%H:%M)" >> rc.txt
