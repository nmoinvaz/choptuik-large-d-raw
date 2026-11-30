#!/bin/bash
# asm of the gated rule N24 (713da19 on main) against its ungated form C24 (bba0002) and the forced base, cs3 probes:
# x64, v3, v4 and arm
export PROBE=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad/asm/probe_src_cs3/lib.rs
H=/Users/nathan/Source
X=x86_64-unknown-linux-gnu; A=aarch64-apple-darwin
an() { python3 asm_analyze.py run_$1_$2/target/$3/release/deps res/$1_$2.json > res/$1_$2.txt; }
{
date -u '+%F %T start'
git -C $H/multidouble-inline-v3-kd checkout -q --detach 713da19 || exit 1
for t in "x64 $X" "v3 $X -C target-cpu=x86-64-v3" "v4 $X -C target-cpu=x86-64-v4" "arm $A"; do set -- $t; n=$1; g=$2; shift 2
  nice -n 10 ./asm_build.sh $H/multidouble-inline-v3-kd N24M $g $n "$@"; an N24M $n $g; echo "N24M $n done $(date -u +%T)"; done
for t in "v3 $X -C target-cpu=x86-64-v3" "v4 $X -C target-cpu=x86-64-v4" "arm $A"; do set -- $t; n=$1; g=$2; shift 2
  nice -n 10 ./asm_build.sh $H/multidouble-inline-main C24M $g $n "$@"; an C24M $n $g; echo "C24M $n done $(date -u +%T)"; done
for t in "v4 $X -C target-cpu=x86-64-v4" "arm $A"; do set -- $t; n=$1; g=$2; shift 2
  nice -n 10 ./asm_build.sh $H/multidouble-inline-mbase MBASE7 $g $n "$@"; an MBASE7 $n $g; echo "MBASE7 $n done $(date -u +%T)"; done
echo done; date -u '+%F %T end'
} > run_n24.log 2>&1
exit
