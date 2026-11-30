#!/bin/bash
# stress_levels.sh TO LEVEL...: for each rules/LEVEL.json make the variant in the scratch worktree and time the stress crate at v3
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad
cd $SP/asm
TO=$1; shift
for L in "$@"; do
  python3 make_variant.py ~/Source/multidouble-inline-bp rules/$L.json > rules/$L.count 2>&1
  ./stress_one.sh ~/Source/multidouble-inline-bp $L x86_64-unknown-linux-gnu v3 $TO -C target-cpu=x86-64-v3
done
echo stress-levels-done "$@" >> stress.txt
