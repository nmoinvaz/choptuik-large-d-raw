#!/bin/bash
# asm for the PR bodies: main base 356e5cb (SIMD1) on v4 and arm; release/5.1 base b0b4f76 (S51) and gated be2f835 (N24R)
# on x64, v3, v4 and arm; cs3 probes
export PROBE=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad/asm/probe_src_cs3/lib.rs
H=/Users/nathan/Source
X=x86_64-unknown-linux-gnu; A=aarch64-apple-darwin
an() { python3 asm_analyze.py run_$1_$2/target/$3/release/deps res/$1_$2.json > res/$1_$2.txt; }
T3=("x64 $X" "v3 $X -C target-cpu=x86-64-v3" "v4 $X -C target-cpu=x86-64-v4" "arm $A")
{
date -u '+%F %T start'
git -C $H/multidouble-inline-v3-kd checkout -q --detach 356e5cb || exit 1
for t in "v4 $X -C target-cpu=x86-64-v4" "arm $A"; do set -- $t; n=$1; g=$2; shift 2
  nice -n 10 ./asm_build.sh $H/multidouble-inline-v3-kd SIMD1 $g $n "$@"; an SIMD1 $n $g; echo "SIMD1 $n done $(date -u +%T)"; done
for p in "S51 b0b4f76" "N24R be2f835"; do set -- $p; V=$1
  git -C $H/multidouble-inline-r51x checkout -q --detach $2 || exit 1
  for t in "x64 $X" "v3 $X -C target-cpu=x86-64-v3" "v4 $X -C target-cpu=x86-64-v4" "arm $A"; do set -- $t; n=$1; g=$2; shift 2
    nice -n 10 ./asm_build.sh $H/multidouble-inline-r51x $V $g $n "$@"; an $V $n $g; echo "$V $n done $(date -u +%T)"; done
done
echo done; date -u '+%F %T end'
} > run_n24b.log 2>&1
exit
