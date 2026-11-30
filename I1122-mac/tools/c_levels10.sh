#!/bin/bash
# from C12 (= C10 without dw.rs): C15 -dd,qd; C16 -od; C17 no closures kept; C18 no names kept
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/769785ea-4aab-4880-bf3c-68fd4d6826f5/scratchpad
cd $SP/asm
python3 - <<'PY'
import json
C=json.load(open("rules/C12.json"))
def mk(n,drop=(),**kw):
    r=json.loads(json.dumps(C)); r["keep_files"]=[f for f in C["keep_files"] if f not in drop]; r.update(kw); json.dump(r,open(f"rules/{n}.json","w"),indent=1)
mk("C15",["dd.rs","qd.rs"]); mk("C16",["od.rs"]); mk("C17",keep_closures=False); mk("C18",keep_names=[])
PY
./c_levels.sh C15 C16 C17 C18
for V in C15 C16 C17 C18; do for t in x64 v3 arm; do tgt=x86_64-unknown-linux-gnu; [ $t = arm ] && tgt=aarch64-apple-darwin; python3 asm_analyze.py run_${V}_$t/target/$tgt/release/deps res/${V}_$t.json > res/${V}_$t.txt; done; done
echo "c10-analyzed" >> builds.txt
