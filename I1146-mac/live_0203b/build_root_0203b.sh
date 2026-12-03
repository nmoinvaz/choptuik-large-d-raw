#!/bin/bash
# #1146: the input tree of run_stop_rule.sh and h17_eta1.py for 2026-12-03 after h17 released. The logs of the three far points come from the raw
# repository at a commit; D 50000's rls.log and release_ls.jsonl are the live files read from mm5 at 06:48 UTC
# (D50000_live_0203b/), which are newer than any pushed commit.
#   bash build_root_0203b.sh <raw clone> <raw commit> <new empty dir>
{
RAW=${1:?raw clone}; REV=${2:?raw commit}; OUT=${3:?new empty directory}; H=$(cd "$(dirname "$0")" && pwd)
for p in I1098-dh170/ladder/D10000/tail_a I1098-mm5/ladder/D20000/tail I1098-mm5/ladder/D20000/tail_nk I1098-mm5/ladder/D50000/tail; do
  mkdir -p "$OUT/$p" || exit 1
  for f in rls.log release_ls.jsonl; do git -C "$RAW" show "$REV:$p/$f" > "$OUT/$p/$f" || exit 1; done
done
cp "$H/D50000_live_0203b/rls.log" "$H/D50000_live_0203b/release_ls.jsonl" "$OUT/I1098-mm5/ladder/D50000/tail/"
exit
}
