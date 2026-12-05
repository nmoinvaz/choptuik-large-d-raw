#!/bin/bash
# usage: sq.sh <branch-suffix>  : squash origin/wip/<suffix> into the worktree, leave staged, report
cd ~/Source/choptuik-1071n || exit 1
b=$1
git merge --squash "origin/wip/$b" 2>&1 | tail -5
git status --short | head -60
