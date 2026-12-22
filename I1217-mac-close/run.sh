#!/bin/bash
# one D a run: run.sh HP_REPO, from the folder of plan_read.py; HP_REPO is a checkout whose hp build is in the python's venv
for a in "3.032" "3.022" "3.028"; do
  nice -n 10 "$2" plan_read.py "$1" in out_$a.json --D=$a --threads=2 >> plan_read.log 2>&1; echo "D $a rc $?" >> plan_read.log
done
nice -n 10 "$2" plan_read.py "$1" in out_mutate.json --D=3.022 --threads=2 --mutate >> plan_read.log 2>&1; echo "mutate rc $?" >> plan_read.log
