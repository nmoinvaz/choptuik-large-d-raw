#!/bin/bash
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad
cd $SP/asm
W=$HOME/Source/multidouble-inline-bd
for V in "$@"; do
  python3 make_variant.py $W rules/$V.json > rules/$V.count
  ./asm_build.sh $W $V x86_64-unknown-linux-gnu x64
  ./asm_build.sh $W $V x86_64-unknown-linux-gnu v3 -C target-cpu=x86-64-v3
  ./asm_build.sh $W $V aarch64-apple-darwin arm
done
echo "c-levels-done $*" >> builds.txt
