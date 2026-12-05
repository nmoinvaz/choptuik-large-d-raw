#!/bin/bash
# run_pilot.sh TREE NAME: check_numbers.py under the float64 audit, from TREE, into NAME.{json,log,out}
T=$1; N=$2; D=$(dirname "$(readlink -f "$0")")
cd "$T" || exit 2
s=$(date +%s)
nice -n 10 /home/nathan/Source/venv-1169/bin/python solver/proof/float64_audit.py --json=$D/$N.json --log=$D/$N.log check_numbers.py > $D/$N.out 2>&1
echo "exit $? seconds $(( $(date +%s) - s ))" >> $D/$N.out
