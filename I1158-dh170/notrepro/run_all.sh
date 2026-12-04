#!/bin/bash
# usage: run_all.sh TREE   runs the six commands of commands.tsv, four at a time, M = 5 first
set -u
TREE=$1; HERE=$(cd "$(dirname "$0")" && pwd)
: > "$TREE/rerun_status.txt"
tac "$HERE/commands.tsv" | while IFS=$'\t' read -r name tag args; do
  echo "$name $tag $args"
done | xargs -P 4 -L 1 bash -c 'name=$0; tag=$1; shift; '"$HERE"'/run_refine.sh '"$TREE"'/solver/proof "$name" "$tag" "$@"'
