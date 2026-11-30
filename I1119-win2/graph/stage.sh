#!/bin/bash
# Copies the profile JSON of ../prof and of ../../I1119-dh370/out into stage/ under the names the graph scripts read:
# prof_<row>_ks<ks>_t<T>.json -> <row>_ks<ks>.json (the thread count is in the row), <row>_ks<ks>_ks<ks>_t<T>.json likewise.
cd "$(dirname "$0")" || exit 1
mkdir -p stage
for f in ../prof/prof_*.json ../../I1119-dh370/out/*.json; do
  b=$(basename "$f" .json); b=${b#prof_}
  b=$(echo "$b" | sed -E 's/_ks([0-9]+)_ks[0-9]+_t[0-9]+$/_ks\1/; s/_ks([0-9]+)_t[0-9]+$/_ks\1/')
  cp "$f" "stage/$b.json"
done
ls stage | wc -l
