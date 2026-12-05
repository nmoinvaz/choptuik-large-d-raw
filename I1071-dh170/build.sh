#!/bin/bash
# build the wip/i1071-ell1 stack: one commit per topic, each the diff of a branch segment merged onto the stack so far
set -u
WT=$HOME/Source/choptuik-1071ell
cd "$WT" || exit 2
SP=$(dirname "$0")
n=0
while IFS=$'\t' read -r base theirs title body; do
  n=$((n+1))
  out=$(git merge-tree --write-tree --merge-base="$base" HEAD "$theirs" 2>&1); rc=$?
  tree=$(echo "$out" | head -1)
  if [ $rc -ne 0 ]; then echo "step $n ($theirs): merge-tree exit $rc"; echo "$out" | head -20; exit 1; fi
  printf '%s\n\n%s\n' "$title" "$(echo "$body" | fold -s -w 72 | sed 's/ *$//')" > "$SP/msg_$n.txt"
  c=$(git commit-tree "$tree" -p HEAD -F "$SP/msg_$n.txt") || exit 3
  git reset -q --hard "$c" || exit 4
  echo "step $n: $(git rev-parse --short HEAD) $title  [$(git diff --shortstat HEAD~1 HEAD)]"
done < "$SP/steps.tsv"
