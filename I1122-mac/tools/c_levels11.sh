#!/bin/bash
# C19 = C12 with no closures and no names kept: forced only in simd, v8, v8_neon, dd, qd, od, dv, qv, ov, linalg, pack, pack/dec
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad
cd $SP/asm
python3 - <<'PY'
import json
C=json.load(open("rules/C12.json")); C["keep_closures"]=False; C["keep_names"]=[]
json.dump(C,open("rules/C19.json","w"),indent=1)
PY
./c_levels.sh C19
for V in C19; do for t in x64 v3 arm; do tgt=x86_64-unknown-linux-gnu; [ $t = arm ] && tgt=aarch64-apple-darwin; python3 asm_analyze.py run_${V}_$t/target/$tgt/release/deps res/${V}_$t.json > res/${V}_$t.txt; done; done
echo "c11-analyzed" >> builds.txt
