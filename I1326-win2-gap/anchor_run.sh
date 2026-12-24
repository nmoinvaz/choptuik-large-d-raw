#!/bin/bash
# the sheet's anchor: locate the known zero from the gap 1 record nearest to it
. /d/choptuik-gapcount-out/env.sh
cd $SRC
FROM=$($PY -c "import json
r=[json.loads(l) for l in open('$OUT/gap1/g_grid.jsonl')]
r=[x for x in r if x['status']=='converged']
print(min(r,key=lambda x:(float(x['A'])-2.7265)**2+4*(float(x['w'])-1.0156)**2)['file'].replace(chr(92),'/'))")
echo "from $FROM"
$PY third_zero.py locate --start=2.73,1.02 --from=$FROM --dir=$OUT/anchor --iters=10 $TUNE
echo "exit $?"
echo "== done $(date -u +%H:%M:%S)"
