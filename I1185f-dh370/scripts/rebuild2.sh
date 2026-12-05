#!/bin/bash
# rebuild2.sh TREE RUNDIR PILOT OUT: rebuilds data/float64_audit.csv and float64_audit_runs.csv from TREE into OUT and reports the byte comparison
T=$1; R=$2; P=$3; O=$4
mkdir -p $O
cd $T
PY=/home/nathan/Source/venv-1169/bin/python
nice -n 10 $PY solver/proof/float64_audit_table.py --items $O/items.json
nice -n 10 $PY solver/proof/float64_audit_table.py $O/items.json data/float64_audit_inventory.json $R $P data/float64_audit_not_run.json $O/float64_audit.csv $O/float64_audit_runs.csv
cmp $O/float64_audit.csv data/float64_audit.csv && cmp $O/float64_audit_runs.csv data/float64_audit_runs.csv && echo "rebuild reproduces both files byte for byte"
echo "rebuild exit done"
