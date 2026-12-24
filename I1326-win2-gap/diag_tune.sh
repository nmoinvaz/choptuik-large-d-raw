#!/bin/bash
# re-tune a tuned point at another radius / order, from its own record: diag_tune.sh record.json tag [tune options]
. /d/choptuik-gapcount-out/env.sh
cd $SRC
f=$1; tag=$2; shift 2
A=$($PY -c "import json,sys;print(json.load(open(sys.argv[1]))['A'])" "$f")
w=$($PY -c "import json,sys;print(json.load(open(sys.argv[1]))['w'])" "$f")
nice -n 10 $PY third_zero.py tune --A=$A --w=$w --from="$f" --out=$OUT/diag/${A}_${w}_$tag.json --log=$OUT/diag/${A}_${w}_$tag.log $TUNE "$@" >/dev/null 2>&1
echo "$A $w $tag exit $?"
