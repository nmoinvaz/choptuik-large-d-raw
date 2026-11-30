#!/bin/bash
# final_asm.sh WORKTREE NAME: the three targets of a final tree, analyzed
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad
cd $SP/asm; W=$1; V=$2
./asm_build.sh $W $V x86_64-unknown-linux-gnu x64
./asm_build.sh $W $V x86_64-unknown-linux-gnu v3 -C target-cpu=x86-64-v3
./asm_build.sh $W $V aarch64-apple-darwin arm
for t in x64 v3 arm; do tgt=x86_64-unknown-linux-gnu; [ $t = arm ] && tgt=aarch64-apple-darwin; python3 asm_analyze.py run_${V}_$t/target/$tgt/release/deps res/${V}_$t.json > res/${V}_$t.txt; done
echo "final-analyzed $V" >> builds.txt
