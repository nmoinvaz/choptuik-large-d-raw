#!/bin/bash
# usage: tune.sh NAME RHO A W --p=...|--from=REC [more options]   starts a detached M = 9 tune
O=/Users/nathan/Source/out-1326z9
N=$1; R=$2; A=$3; W=$4; shift 4
nohup $O/bin/run.sh $N m7_wind.py tune --M=9 --rho=$R --A=$A --w=$W "$@" --out=$O/$N.json --log=$O/logs/$N.log >/dev/null 2>&1 &
echo "$N pid $!"
