#!/bin/bash
# ctrl_run.sh K MULT ENTRY : control in the scratch tree (~/Source/choptuik-1185x): entry removed from the recomplete key, combine key removed
K=$1; MULT=$2; ENTRY=$3
T=~/Source/choptuik-1185x; PY=~/Source/venv-1169/bin/python
cd $T/solver/inner_amp && git checkout -q planted_checks_k$K.json planted_results_k$K.jsonl
$PY - $K "$ENTRY" <<'PYEOF'
import json, sys
K, entry = sys.argv[1], sys.argv[2]
p = f"planted_checks_k{K}.json"
c = json.load(open(p)); c[f"K{K} recomplete"].pop(entry); c.pop(f"K{K} combine")
json.dump(c, open(p, "w"), indent=1)
PYEOF
nice -n 10 $PY ~/Source/i1185-dh370-work/ctrl.py $K $MULT recomplete 2>&1 | grep -E "CONTROL|$ENTRY|zero at"
nice -n 10 $PY planted_k$K.py combine > /dev/null 2>&1; echo "combine exit $?"
cd $T && nice -n 10 $PY ~/Source/i1185-dh370-logs/run_stages.py k${K}_stages
python3 - $K <<'PYEOF'
import json, sys
K = sys.argv[1]
c = json.load(open(f"solver/inner_amp/planted_checks_k{K}.json"))
for k, v in c[f"K{K} recomplete"].items():
    if "8/1" in k and "BP" in k: print(k, "truth im_x", v["truth"])
PYEOF
git checkout -q solver/inner_amp/planted_checks_k$K.json solver/inner_amp/planted_results_k$K.jsonl
