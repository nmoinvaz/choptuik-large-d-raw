#!/bin/bash
# fetch the dh370 profile JSON into this directory under the names tab_rx.py reads (the doubled _ks<ks> of the run name is dropped)
cd "$(dirname "$0")"
for f in $(hc exec --on dh370-fedora 'bash -lc "ls ~/Source/i1119/raw/out/*.json"' 2>&1 | tr -d '\r'); do
  b=$(python3 -c "import re,sys,os; print(re.sub(r'_ks(\d+)_ks\1(_t\d+)?\$', r'_ks\1', os.path.basename(sys.argv[1])[:-5]))" $f)
  hc file read --on dh370-fedora "$f" > $b.json 2>/dev/null
done
ls
