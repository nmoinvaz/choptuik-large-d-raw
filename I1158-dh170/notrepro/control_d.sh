#!/bin/bash
# usage: control_d.sh TREE_SOLVER_PROOF   control (d): M3_b's start with one digit of p[0] changed (1e-12), one full iteration.
# Its first line must differ from the first line of the stored M3_b and of the stored M3_c logs.
set -u
PROOF=$1; HERE=$(cd "$(dirname "$0")" && pwd)
P0=$(awk -F'\t' '$1=="M3_b"{print $3}' "$HERE/commands.tsv" | sed -E 's/.*--p=//')
P1=$(echo "$P0" | sed -E 's/^2\.7264758856311/2.7264758856321/')
[ "$P0" != "$P1" ] || { echo "the digit was not changed"; exit 3; }
"$HERE/run_refine.sh" "$PROOF" M3_b rrx refine 3 --iters=1 --modes=full --p="$P1"
