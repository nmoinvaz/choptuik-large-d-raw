#!/bin/zsh
# every command of REPORT.md, with its exit code
cd ~/w361f/solver/proof
PY=~/venv/bin/python
T13=~/out361f/tables_K13_J800.json
T11=~/out361f/tables_K11_J800.json
run() { name=$1; shift; nice -n 10 $PY route3_late.py "$@" > ~/out361f/log_$name.log 2>&1; echo "$name: exit $? : route3_late.py $*" ; }
run lemmas --lemmas
run lemmas_c1small --lemmas --mutate=c1small
run lemmas_c2small --lemmas --mutate=c2small
run planted --planted
run planted_qsmall --planted --mutate=qsmall
run planted_lplant --planted --mutate=lplant
run check13 --check $T13
run check11 --check $T11
for m in Esmall qsmall phase P2 lplant Asmall c1small c2small; do run check13_$m --check $T13 --mutate=$m; done
run verdict13 --verdict $T13
run verdict11 --verdict $T11
run verdict13_Wsmall --verdict $T13 --mutate=Wsmall
