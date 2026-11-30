#!/bin/bash
# C8 L2+linalg+series (no pack); C9 L2+series+pack (no linalg); C10 L2+linalg+pack (no series)
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad
cd $SP/asm
python3 - <<'PY'
import json
L2=json.load(open("rules/L2.json"))
def mk(n,ex):
    r=json.loads(json.dumps(L2)); r["keep_files"]=L2["keep_files"]+ex; json.dump(r,open(f"rules/{n}.json","w"),indent=1)
mk("C8",["linalg.rs","series.rs"]); mk("C9",["series.rs","pack.rs","pack/dec.rs"]); mk("C10",["linalg.rs","pack.rs","pack/dec.rs"])
PY
./c_levels.sh C8 C9 C10
for V in C8 C9 C10; do for t in x64 v3 arm; do tgt=x86_64-unknown-linux-gnu; [ $t = arm ] && tgt=aarch64-apple-darwin; python3 asm_analyze.py run_${V}_$t/target/$tgt/release/deps res/${V}_$t.json > res/${V}_$t.txt; done; done
echo "c8-analyzed" >> builds.txt
