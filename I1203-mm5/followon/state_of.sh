#!/bin/bash
# the converged state of a D at M': state_of.sh OUT_DIR Mp
jq -r --argjson m $2 'select(.converged==true and .Mp==$m) | .saved' $1/step1/solve.jsonl | tail -1
