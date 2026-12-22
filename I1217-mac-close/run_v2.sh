#!/bin/bash
# D 3.022, its control, then D 3.028: run_v2.sh HP_REPO PYTHON, from the folder of plan_read_v2.py and in/
run() { nice -n 10 "$py" plan_read_v2.py "$repo" in "$@" --threads=2 >> plan_read_v2.log 2>&1; echo "$* rc $?" >> plan_read_v2.log; }
repo=$1; py=$2
run out_3.022.json --D=3.022
run out_mutate.json --D=3.022 --mutate
run out_3.028.json --D=3.028
