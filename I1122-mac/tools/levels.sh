#!/bin/bash
# levels.sh LEVEL...: variant from rules/LEVEL.json over the scratch worktree, asm build at the x86-64 default
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad
cd $SP/asm
for L in "$@"; do
  python3 make_variant.py ~/Source/multidouble-inline-bp rules/$L.json > rules/$L.count 2>&1
  ./asm_build.sh ~/Source/multidouble-inline-bp $L x86_64-unknown-linux-gnu x64
done
echo levels-done "$@" >> builds.txt
