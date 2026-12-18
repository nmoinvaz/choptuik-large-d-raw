#!/bin/bash
# prep_prab.sh : #1301's arms on mm5, one worktree each, detached at main 556128db6. K, L and S merge the pull
# request head fixed in the issue (#1285, #1297, #1291), as GitHub's merge would. Records arm.txt per arm.
S=$HOME/Source; C=$S/choptuik-large-d; O=$S/raw-1301/I1301-mm5/build
BASE=556128db6
head_of() { case $1 in M) echo "" ;; K) echo 81d803717 ;; L) echo bfc3be1ea ;; S) echo 085be0593 ;; *) return 1 ;; esac; }
mkdir -p "$O"
for A in M K L S; do
  W=$S/prab-$A; mkdir -p "$O/$A"
  H=$(head_of $A)
  [ -d "$W" ] || git -C "$C" worktree add -q --detach "$W" $BASE || { echo "$A: worktree failed"; exit 1; }
  if [ -n "$H" ]; then
    git -C "$W" -c commit.gpgsign=false merge -q --no-ff --no-edit "$H" > "$O/$A/merge.log" 2>&1 || { echo "$A: merge failed"; exit 1; }
  fi
  { echo "arm $A"; echo "base $BASE"; echo "pr_head ${H:-none}"; echo "HEAD $(git -C "$W" rev-parse HEAD)";
    echo "tree $(git -C "$W" rev-parse HEAD^{tree})"; git -C "$W" diff --stat $BASE HEAD -- hp; } > "$O/$A/arm.txt"
  echo "$A: $(sed -n 4p "$O/$A/arm.txt")"
done
