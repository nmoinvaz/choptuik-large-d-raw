#!/bin/bash
# reg.sh REGISTRY: registers K19 (plants from the full run pfull_k19), K21, K20 and K22 from run/kK/ (each stage with its stored work removed)
REG=$1
PY=~/Source/venv-1169/bin/python
T=~/Source/choptuik-1191
W=~/Source/i1191-dh370-work/k6
NOW=$(date -u '+%Y-%m-%d')
rm_dir() { mkdir -p ~/.local/share/Trash/files; [ -e "$1" ] && mv "$1" ~/.local/share/Trash/files/"$(basename "$1")".$$.$RANDOM; true; }
rm_dir $W/reg; mkdir -p $W/reg/k19
for f in $W/run/k19/*.json $W/run/k19/*.out; do cp -p $f $W/reg/k19/; done
for e in json out; do cp -p $W/run/pfull_k19/plants.$e $W/reg/k19/plants.$e; done
reg() { K=$1; DIR=$2; NOTE=$3; shift 3
  $PY $T/solver/proof/float64_audit_stages.py $REG solver/inner_amp/planted_k$K.py $DIR/ "$@" --note="$NOTE"; }
ST="converge plants plants-check real ring calib recomplete project combine table"
BASE="made $NOW on dh370 on the routed code (the run tree is f5149e2c, whose solver/inner_amp is main's 97cd0b97): each stage of planted_kK.py run with the stored work of that stage removed in a scratch copy of the data"
reg 19 $W/reg/k19 "${BASE//planted_kK.py/planted_k19.py --nodes scan41J1250}; plants: all 51 records recomputed in one run (1011 s); real: the 3 N0 scan41J1250 records; ring: the C18-* completions (the BP calibration sums C13-C17 kept from the store)" $ST
reg 21 $W/run/k21 "${BASE//planted_kK.py/planted_k21.py}; plants: 3 of the 51 records recomputed (C-EXP, P-ARC wt=1.0000, REFIT P-ARC wt=1.0000); real: the 3 N0 records; ring: the C20-* completions (the BP calibration sums C13-C19 kept from the store)" $ST
reg 20 $W/run/k20 "${BASE//planted_kK.py/planted_k20.py}; plants: 3 of the 51 records recomputed (C-EXP, P-ARC wt=1.0000, REFIT P-ARC wt=1.0000), the other 48 would take about 25 min; real: the 3 N0 records; ring: the C19-* completions (the BP calibration sums C13-C18 kept from the store)" $ST
reg 22 $W/run/k22 "${BASE//planted_kK.py/planted_k22.py}; plants: 3 of the 51 records recomputed (C-EXP, P-ARC wt=1.0000, REFIT P-ARC wt=1.0000), the other 48 would take about 25 min; real: the 3 N0 records; ring: the C21-* completions (the BP calibration sums C13-C20 kept from the store)" $ST
