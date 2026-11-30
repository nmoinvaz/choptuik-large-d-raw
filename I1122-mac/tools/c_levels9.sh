#!/bin/bash
# C11 = C10 - pack/dec; C12 = C10 - dw; C13 = C10 - dv,qv,ov; C14 = C10 - dd,qd,od
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad
cd $SP/asm
python3 - <<'PY'
import json
C=json.load(open("rules/C10.json"))
def mk(n,drop):
    r=json.loads(json.dumps(C)); r["keep_files"]=[f for f in C["keep_files"] if f not in drop]; json.dump(r,open(f"rules/{n}.json","w"),indent=1)
mk("C11",["pack/dec.rs"]); mk("C12",["dw.rs"]); mk("C13",["dv.rs","qv.rs","ov.rs"]); mk("C14",["dd.rs","qd.rs","od.rs"])
PY
./c_levels.sh C11 C12 C13 C14
for V in C11 C12 C13 C14; do for t in x64 v3 arm; do tgt=x86_64-unknown-linux-gnu; [ $t = arm ] && tgt=aarch64-apple-darwin; python3 asm_analyze.py run_${V}_$t/target/$tgt/release/deps res/${V}_$t.json > res/${V}_$t.txt; done; done
echo "c9-analyzed" >> builds.txt
