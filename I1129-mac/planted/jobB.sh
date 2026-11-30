#!/bin/bash
{
cd "$(dirname "$0")"
R() { tag=$1; shift; echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; nice -n 10 /Users/nathan/venv-314/bin/python band1_join.py "$@" --json=$tag.json > $tag.log 2>&1; echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; }
R band1_D1000_zJ0.667 ampl_D1000_b641.npz --N=499 --zJ=0.6666666666666667
R band1_D1000_zJ0.667_plant600 ampl_D1000_b641.npz --N=499 --zJ=0.6666666666666667 --plant=600
R band1_D1000_zJ0.5_ctl ampl_D1000_b641.npz --N=499 --zJ=0.5
R band1_D1000_zJ0.8 ampl_D1000_b641.npz --N=499 --zJ=0.8
echo "== jobB done $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt
exit
}
