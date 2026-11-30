#!/bin/bash
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad
cd $SP/asm
B=~/Source/multidouble-inline-base; A=~/Source/multidouble-inline-r51
./asm_build.sh $A A x86_64-unknown-linux-gnu x64
./asm_build.sh $B base x86_64-unknown-linux-gnu v3 "-C target-cpu=x86-64-v3"
./asm_build.sh $A A x86_64-unknown-linux-gnu v3 "-C target-cpu=x86-64-v3"
./asm_build.sh $B base aarch64-apple-darwin arm
./asm_build.sh $A A aarch64-apple-darwin arm
echo done >> builds.txt
