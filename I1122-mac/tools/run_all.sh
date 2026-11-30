#!/bin/bash
# run_all.sh: analyze every run dir into res/<variant>_<target>.json
cd "$(dirname "$0")"
for d in run_*; do
  n=${d#run_}; v=${n%%_*}; t=${n#*_}; [ "$t" = x64b ] && t=x64
  tgt=x86_64-unknown-linux-gnu; [ "$t" = arm ] && tgt=aarch64-apple-darwin
  python3 asm_analyze.py $d/target/$tgt/release/deps res/${v}_${t}.json > res/${v}_${t}.txt
done
