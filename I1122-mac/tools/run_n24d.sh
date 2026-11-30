#!/bin/bash
# release/5.1 head ede39e9 (B51P), default probe set
unset PROBE
H=/Users/nathan/Source
X=x86_64-unknown-linux-gnu; A=aarch64-apple-darwin
an() { python3 asm_analyze.py run_$1_$2/target/$3/release/deps res/$1_$2.json > res/$1_$2.txt; }
{
date -u '+%F %T start'
for p in "B51P ede39e9"; do set -- $p; V=$1
  git -C $H/multidouble-inline-r51x checkout -q --detach $2 || exit 1
  for t in "x64 $X" "v3 $X -C target-cpu=x86-64-v3" "v4 $X -C target-cpu=x86-64-v4" "arm $A"; do set -- $t; n=$1; g=$2; shift 2
    nice -n 10 ./asm_build.sh $H/multidouble-inline-r51x $V $g $n "$@"; an $V $n $g; echo "$V $n done $(date -u +%T)"; done
done
echo done; date -u '+%F %T end'
} > run_n24d.log 2>&1
exit
