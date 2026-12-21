#!/bin/bash
# t5: PR #1315's review checks; each line: name, rc, seconds
cd "$HOME/Source/octo-1239/hp" || exit 1
PY=$HOME/Source/venv-i1239o/bin/python
O=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/pr1315
run() { n=$1; shift; t=$(date +%s); nice -n 10 gtimeout 3600 $PY "$@" > $O/$n.log 2>&1; rc=$?; echo "$n rc $rc $(( $(date +%s) - t )) s" >> $O/done.txt; }
run subspace_od_s subspace_check.py --cases=od_s
run subspace_od_s_order subspace_check.py --cases=od_s --mutate=order
run newton_od_check newton_od_check.py
run newton_od_cap newton_od_check.py --cases=junk --mutate=cap
run newton_od_fallback_offset newton_od_check.py --cases=fallback --mutate=offset
echo "end $(date -u +%H:%M)" >> $O/done.txt
