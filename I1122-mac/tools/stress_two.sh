#!/bin/bash
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad
cd $SP/asm
./stress_build.sh ~/Source/multidouble-inline-base base x86_64-unknown-linux-gnu v3 -C target-cpu=x86-64-v3
./stress_build.sh ~/Source/multidouble-inline-r51 A x86_64-unknown-linux-gnu v3 -C target-cpu=x86-64-v3
echo stress-two-done >> stress.txt
