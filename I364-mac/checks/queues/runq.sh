#!/bin/bash
# usage: runq.sh QUEUEFILE ; each line "name<TAB>command"; runs in the checks folder under nice 10
OUT=$HOME/Source/raw-i364/I364-mac/checks
cd "$OUT" || exit 1
P=/Users/nathan/venv-314/bin/python
S=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/agent-af56fd4c2f8bf9f1f/solver/proof
export P S OUT
while IFS=$'\t' read -r name cmd; do
  [ -z "$name" ] && continue
  case "$name" in \#*) continue;; esac
  start=$(date -u '+%Y-%m-%d %H:%M:%S'); t0=$(date +%s)
  echo "\$ $cmd" > "$OUT/$name.out"
  eval "nice -n 10 $cmd" >> "$OUT/$name.out" 2>&1
  rc=$?
  t1=$(date +%s); end=$(date -u '+%Y-%m-%d %H:%M:%S')
  printf '%s\t%s\t%s\t%ss\texit %s\t%s\n' "$name" "$start" "$end" "$((t1-t0))" "$rc" "$cmd" >> "$OUT/runs.tsv"
done < "$1"
echo "queue $1 done $(date -u '+%Y-%m-%d %H:%M:%S')" >> "$OUT/runs.tsv"
