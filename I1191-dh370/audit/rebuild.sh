#!/bin/bash
# rebuild.sh TREE RUNDIR PILOT: the documented rebuild of data/float64_audit.csv and float64_audit_runs.csv from TREE, byte-compared with the committed files
set -e
T=$1; R=$2; P=$3; O=$(mktemp -d)
cd $T
/home/nathan/Source/venv-1169/bin/python solver/proof/float64_audit_table.py --items $O/items.json
/home/nathan/Source/venv-1169/bin/python solver/proof/float64_audit_table.py $O/items.json data/float64_audit_inventory.json $R $P data/float64_audit_not_run.json $O/float64_audit.csv $O/float64_audit_runs.csv
cmp $O/float64_audit.csv data/float64_audit.csv && cmp $O/float64_audit_runs.csv data/float64_audit_runs.csv && echo "rebuild reproduces both files byte for byte"
