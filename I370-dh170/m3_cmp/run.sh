#!/bin/bash
# usage: run.sh BASE_DIR PORT_RAW : M = 3 refactor identity, with controls (all must fire).
BASE=$1; PORT=$2; O=$(dirname $0); PY=python3
echo "== JSON, base vs port (jump_M3 of step 5)"; $PY $O/cmp_json.py $BASE/cert.json $PORT/lemmas_M_runs/lemma6a_M3_cert.json; echo "exit $?"
echo "== control: one digit of rho6a changed in a copy"
$PY - "$BASE/cert.json" "$O/ctl_cert.json" <<'PYEOF'
import json, sys
j = json.load(open(sys.argv[1]))
def mut(x):
    if isinstance(x, dict):
        for k, v in x.items():
            if k == "Gslow_inv_max":
                x[k] = x[k] + "1" if isinstance(x[k], str) else x[k] * (1 + 1e-12)
                return True
            if mut(v): return True
    return False
assert mut(j), "no Gslow_inv_max key"
json.dump(j, open(sys.argv[2], "w"))
PYEOF
$PY $O/cmp_json.py $BASE/cert.json $O/ctl_cert.json; echo "exit $? (wanted 1)"
echo "== B file, raw cmp"; cmp $BASE/B.json $PORT/lemmas_M_runs/lemma6a_M3_cert_B.json; echo "exit $?"
mask() { sed -E 's/"sec": *[0-9.eE+-]+/"sec": 0/' "$1"; }
echo "== B file with sec masked, cmp"; cmp <(mask $BASE/B.json) <(mask $PORT/lemmas_M_runs/lemma6a_M3_cert_B.json); echo "exit $? (wanted 0)"
echo "== control: one digit of B changed in a copy, masked"
$PY - "$BASE/B.json" "$O/ctl_B.json" <<'PYEOF'
import sys, re
t = open(sys.argv[1]).read()
i = t.index('"B"') + 300
m = re.search(r"[0-9]", t[i:])
j = i + m.start()
t = t[:j] + str((int(t[j]) + 1) % 10) + t[j + 1:]
open(sys.argv[2], "w").write(t)
PYEOF
cmp <(mask $BASE/B.json) <(mask $O/ctl_B.json); echo "exit $? (wanted 1)"
echo "== B file, F3 (stored step5-F3) vs port"; F3=$HOME/Source/raw-i1162/I1159-dh370/step5-F3
cmp <(mask $F3/lemmas_M_runs/lemma6a_M3_cert_B.json) <(mask $PORT/lemmas_M_runs/lemma6a_M3_cert_B.json); echo "exit $?"
echo "== JSON, F3 vs port"; $PY $O/cmp_json.py $F3/lemmas_M_runs/lemma6a_M3_cert.json $PORT/lemmas_M_runs/lemma6a_M3_cert.json; echo "exit $?"
echo "== JSON, stored record in the repository vs port"; $PY $O/cmp_json.py $HOME/Source/choptuik-370/solver/proof/lemmas_M_runs/lemma6a_M3_cert.json $PORT/lemmas_M_runs/lemma6a_M3_cert.json; echo "exit $?"
