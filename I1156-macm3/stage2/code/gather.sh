#!/bin/bash
# Copy every ended stage-2 job's files (those with a _result.json) and the jobs_*.out logs from each machine into the
# raw runs folder, then check each copy against the machine's sha256. Already-copied files that match are skipped.
#   gather.sh OUTDIR
{
OUT=$1
mkdir -p "$OUT" || exit 1
bad=0
for m in macbook-air-m3 dh170-fedora dh370-fedora; do
  sums=$(hc exec --on "$m" -- bash -lc 'cd ~/Source/i1156-probe/stage2/runs || exit 1
    s=sha256sum; command -v sha256sum >/dev/null || s="shasum -a 256"
    for r in s2_*_result.json; do [ -f "$r" ] || continue; p=${r%_result.json}
      $s "$p"_result.json "$p"_bisect.jsonl "$p".log; [ -f "$p"_central_sub.npy ] && $s "$p"_central_sub.npy; done
    cd .. && $s jobs_*.out | sed "s#  #  ../#"' 2>/dev/null | grep -E '^[0-9a-f]{64}  ')
  while read -r h f; do
    b=$(basename "$f")
    [ -f "$OUT/$b" ] && [ "$(shasum -a 256 "$OUT/$b" | cut -c1-64)" = "$h" ] && continue
    hc exec --on "$m" -- bash -lc "cat ~/Source/i1156-probe/stage2/runs/$f" > "$OUT/$b" 2>/dev/null
    l=$(shasum -a 256 "$OUT/$b" | cut -c1-64)
    if [ "$l" = "$h" ]; then echo "ok   $m $b"; else echo "BAD  $m $b ($l against $h)"; bad=1; fi
  done <<< "$sums"
done
exit $bad
}
