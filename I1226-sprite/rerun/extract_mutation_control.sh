#!/bin/bash
# control for extract_tail.py: +1e-34 on the last accepted M 32 Delta of one record's rls13 log must fail the parts-vs-string check (rc 1);
# the unmutated copy must pass (rc 0).   bash extract_mutation_control.sh RAW
RAW=$1; T=$(mktemp -d /tmp/mut1221_XXXX); mkdir -p $T/raw/I1177-t; cp -r $RAW/I1177-win2/below216/D196.0 $T/raw/I1177-t/D196.0
H=$(dirname "$(readlink -f "$0")")
nice -n 10 ~/venv/bin/python -I $H/extract_tail.py $T/raw $T/ok.csv > /dev/null; echo "unmutated rc=$? (must be 0)"
~/venv/bin/python -I - $T/raw/I1177-t/D196.0/rls13/release_ls.jsonl <<'P'
import json, sys
p = sys.argv[1]
L = [json.loads(x) for x in open(p) if x.strip()]
a = [r for r in L if r.get('accepted') and r.get('harm') == 13 and 'Delta' in r][-1]
d = a['Delta']; a['Delta'] = d[:-12] + str(int(d[-12:]) + 10**6).zfill(12)
open(p, 'w').write('\n'.join(json.dumps(r) for r in L) + '\n')
P
nice -n 10 ~/venv/bin/python -I $H/extract_tail.py $T/raw $T/bad.csv > /dev/null; echo "mutated rc=$? (must be 1)"
