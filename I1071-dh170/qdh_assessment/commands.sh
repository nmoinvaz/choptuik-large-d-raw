#!/bin/bash
# Read-only commands behind the assessment on #1071; run in a clone of choptuik-large-d after `git fetch origin`.
# Main at the time: 3646928c (conflict lists were the same at e0a7aaef). Branch tips: claude/qd-mac-on-main b7fa1eb2, wip/t101-mac 0129a65a.
M=origin/main; B=origin/claude/qd-mac-on-main; T=origin/wip/t101-mac
git rev-list --no-merges --reverse $M..$B $T | awk '!s[$0]++'           # the 45 non-merge commits (48 with 3 merges)
git rev-list $M..$B $T | wc -l                                           # 48
git merge-tree --write-tree --name-only $M $B                            # 7 conflicted files
git merge-tree --write-tree --name-only $M $T                            # 8 conflicted files
git merge-base --is-ancestor origin/wip/qd-horizon $B                    # yes: wip/qd-horizon, wip/qd-mac, claude/qd-horizon-on-main are inside $B
git diff --no-renames --name-only --diff-filter=A $M $B -- hp/data      # 648 data files the branch adds
git grep -n -E "wip/qd-horizon|wip/t101-mac|QdhSolver|full_step_check|qdh_" $M -- . ':!hp/data'   # what main cites
# blob match against the raw repository: git ls-tree -r origin/main in choptuik-large-d-raw, compare third column
