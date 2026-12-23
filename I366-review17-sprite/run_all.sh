#!/bin/sh
cd ~/w366u/solver/proof
PY=~/venv/bin/python; G=$HOME/out366u/runs/grid.npz; O=$HOME/out366u/final
mkdir -p $O
r() { n=$1; shift; nice -n 10 $PY b5_flow_review.py "$@" > $O/$n.log 2>&1; echo "$n exit $?" >> $O/exits.txt; }
: > $O/exits.txt
( r series series --N=40 --check; r domain domain; r domain_sym domain --sym; r domain_zmax domain --zmax=0.0075; r joint joint; r joint_mut joint --mutate=exp ) &
( r label label --json=$O/label.json; r label_dropP label --mutate=dropP --z0=0.0001; r label_sign label --mutate=sign --z0=0.0005; r label_0091 label --ustar=0.0091 --z0=0.0001; r label_0085 label --ustar=0.0085 --z0=0.0001 ) &
( r flow flow --cache=$G --json=$O/flow.json; r flow_forcex100 flow --cache=$G --mutate=forcex100; r flow_fastsign flow --cache=$G --mutate=fastsign ) &
wait
